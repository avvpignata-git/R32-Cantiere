use craft_mime::{Limits, is_field_name, parse, parse_params, split_headers, split_multipart, transfer};

#[derive(Debug, PartialEq, Eq)]
enum Rejected { Limit, Incomplete, Unsupported, Transfer }
#[derive(Debug, PartialEq, Eq)]
struct Entry {
    ordinal: usize,
    // These are claims made by the sender, never used as filesystem paths.
    declared_name: Option<String>,
    declared_media_type: Option<String>,
    decoded_size: usize,
}
fn manifest(raw: &[u8], limits: &Limits) -> Result<Vec<Entry>, Rejected> {
    let msg = parse(raw, limits);
    if msg.truncated || limits.max_parts == 0 { return Err(Rejected::Limit); }
    shape(raw, true, limits, 0)?;
    Ok(msg.root.leaves().into_iter()
        .filter_map(|leaf| {
            let name = leaf.file_name();
            if leaf.disposition().value != "attachment" && name.is_none() { return None; }
            Some((leaf, name))
        })
        .enumerate()
        .map(|(i, (leaf, name))| Entry {
            ordinal: i + 1, declared_name: name,
            declared_media_type: leaf.declared_media_type().map(str::to_owned),
            decoded_size: leaf.data().len(),
        }).collect())
}

fn shape(raw: &[u8], top: bool, limits: &Limits, depth: usize) -> Result<(), Rejected> {
    // The tolerant parser accepts a missing header separator. For intake, require one in
    // every entity and reject lines the parser could reinterpret as prematurely starting a body.
    let mut have_field = false;
    let mut separator = false;
    for line in raw.split_inclusive(|&b| b == b'\n') {
        let line = line.strip_suffix(b"\n").ok_or(Rejected::Incomplete)?;
        let line = line.strip_suffix(b"\r").unwrap_or(line);
        if line.is_empty() { separator = true; break; }
        if line.contains(&b'\r') || line.contains(&0) { return Err(Rejected::Incomplete); }
        if matches!(line.first(), Some(b' ' | b'\t')) {
            if !have_field { return Err(Rejected::Incomplete); }
        } else {
            let end = line.iter().position(|&b| b == b':').ok_or(Rejected::Incomplete)?;
            if !is_field_name(&line[..end]) { return Err(Rejected::Incomplete); }
            have_field = true;
        }
    }
    if !separator { return Err(Rejected::Incomplete); }
    let (headers, body) = split_headers(raw, top, limits);
    for field in ["content-type", "content-disposition", "content-transfer-encoding"] {
        if headers.all(field).count() > 1 { return Err(Rejected::Unsupported); }
    }
    let media = headers.get("content-type").map(parse_params).unwrap_or_default();
    let enc = headers.get("content-transfer-encoding").unwrap_or("").trim().to_ascii_lowercase();
    if media.value.starts_with("message/") { return Err(Rejected::Unsupported); }
    if media.value.starts_with("multipart/") {
        if let Some(disposition) = headers.get("content-disposition").map(parse_params) {
            if disposition.value == "attachment" || disposition.get("filename").is_some() { return Err(Rejected::Unsupported); }
        }
        if media.get("name").is_some() { return Err(Rejected::Unsupported); }
        if !matches!(media.value.as_str(), "multipart/mixed" | "multipart/alternative" | "multipart/related")
            || !matches!(enc.as_str(), "" | "7bit" | "8bit" | "binary") {
            return Err(Rejected::Unsupported);
        }
        let boundary = media.get("boundary").filter(|b| !b.is_empty() && b.len() <= 70 && b.is_ascii() && !b.ends_with(' '))
            .ok_or(Rejected::Incomplete)?;
        if depth >= limits.max_depth.min(Limits::HARD_MAX_DEPTH) { return Err(Rejected::Limit); }
        let marker = format!("--{boundary}");
        let mut opened = 0usize;
        let mut closed = false;
        for l in body.split(|&b| b == b'\n') {
            let l = l.strip_suffix(b"\r").unwrap_or(l);
            let Some(tail) = l.strip_prefix(marker.as_bytes()) else { continue; };
            let (close, tail) = tail.strip_prefix(b"--").map_or((false, tail), |rest| (true, rest));
            if !tail.iter().all(|b| matches!(b, b' ' | b'\t')) { continue; }
            if close { closed = true; break; }
            opened += 1;
            if opened > limits.max_parts { return Err(Rejected::Limit); }
        }
        if !closed || opened == 0 { return Err(Rejected::Incomplete); }
        let parts = split_multipart(body, boundary, opened);
        if parts.len() != opened { return Err(Rejected::Incomplete); }
        for part in parts { shape(part, false, limits, depth + 1)?; }
        return Ok(());
    }
    match enc.as_str() {
        "" | "7bit" | "8bit" | "binary" => Ok(()),
        "base64" => {
            let compact: Vec<u8> = body.iter().copied().filter(|b| !matches!(b, b'\r' | b'\n' | b' ' | b'\t')).collect();
            // The upstream decoder repairs malformed input. Only canonical encodings qualify.
            if transfer::base64(&transfer::base64_decode(&compact)).as_bytes() == compact {
                Ok(())
            } else { Err(Rejected::Transfer) }
        }
        _ => Err(Rejected::Unsupported),
    }
}

fn capped() -> Limits {
    Limits { max_input: 1 << 20, max_parts: 64, max_depth: 8, max_decoded: 1 << 20,
             max_header_fields: 64, max_header_value: 4096, max_header_block: 16384, ..Limits::default() }
}
fn fixture(name: &str) -> Vec<u8> {
    std::fs::read(std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/r33-fixtures").join(name)).unwrap()
}
fn hex(bytes: &[u8]) -> String { bytes.iter().map(|b| format!("{b:02x}")).collect() }

#[test]
fn rust_and_python_names_and_decoded_bytes() {
    for name in ["names", "nested", "nameless"] {
        let raw = fixture(&format!("{name}.eml"));
        let rows = manifest(&raw, &capped()).unwrap();
        let parsed = parse(&raw, &capped());
        let attachments = parsed.root.leaves().into_iter().filter(|p| p.disposition().value == "attachment" || p.file_name().is_some());
        let mut actual = String::new();
        for (row, part) in rows.iter().zip(attachments) {
            let n = row.declared_name.as_deref().map_or_else(|| "-".into(), |s| hex(s.as_bytes()));
            let media = row.declared_media_type.as_deref().unwrap_or("-");
            assert_eq!(row.decoded_size, part.data().len());
            actual.push_str(&format!("{}\t{}\t{}\t{}\t{}\n", row.ordinal, n, media, row.decoded_size, hex(part.data())));
        }
        assert_eq!(actual.as_bytes(), fixture(&format!("{name}.oracle.tsv")));
    }
}

#[test]
fn parser_marks_limit_but_not_missing_delimiter() {
    let raw = fixture("missing-close.eml");
    let tolerant = parse(&raw, &capped());
    assert!(!tolerant.truncated);
    assert!(tolerant.root.leaves().iter().any(|p| p.file_name().is_some()));
    assert_eq!(manifest(&raw, &capped()), Err(Rejected::Incomplete));
}

#[test]
fn malformed_inputs_do_not_return_partial_entries() {
    for (name, expected) in [
        ("missing-close", Rejected::Incomplete), ("nested-cut", Rejected::Incomplete),
        ("missing-separator", Rejected::Incomplete), ("ambiguous", Rejected::Unsupported),
        ("malformed-b64", Rejected::Transfer), ("qp-deferred", Rejected::Unsupported),
        ("message-deferred", Rejected::Unsupported),
    ] { assert_eq!(manifest(&fixture(&format!("{name}.eml")), &capped()), Err(expected), "{name}"); }
}

#[test]
fn each_budget_rejects_all() {
    let raw = fixture("names.eml");
    let cap = capped();
    for limits in [
        Limits { max_input: raw.len() - 1, ..cap },
        Limits { max_parts: 2, ..cap },
        Limits { max_depth: 0, ..cap },
        Limits { max_decoded: 2, ..cap },
        Limits { max_header_fields: 1, ..cap },
        Limits { max_header_value: 5, ..cap },
        Limits { max_header_block: 5, ..cap },
    ] { assert_eq!(manifest(&raw, &limits), Err(Rejected::Limit)); }
}

#[test]
#[ignore = "microbenchmark; run in release on an idle host"]
fn bounded_microbench() {
    use std::{hint::black_box, time::Instant};
    let small = fixture("names.eml");
    let mut large = b"Content-Disposition: attachment\r\nContent-Transfer-Encoding: base64\r\n\r\n".to_vec();
    large.extend(transfer::base64_lines(&vec![48u8; 700 * 1024]));
    let limits = capped();
    for (name, data, loops) in [("small", small, 1000), ("700KiB_base64", large, 50)] {
        assert!(manifest(&data, &limits).is_ok());
        let mut strict = Vec::new();
        let mut tolerant = Vec::new();
        for round in 0..9 {
            for checked in [round % 2 == 0, round % 2 != 0] {
                let t = Instant::now();
                for _ in 0..loops {
                    if checked { black_box(manifest(black_box(&data), &limits)).unwrap(); }
                    else { black_box(parse(black_box(&data), &limits)); }
                }
                let ns = t.elapsed().as_nanos() / loops;
                if checked { strict.push(ns); } else { tolerant.push(ns); }
            }
        }
        strict.sort_unstable();
        tolerant.sort_unstable();
        println!("{name}: bytes={} parse_median_ns={} manifest_median_ns={}", data.len(), tolerant[4], strict[4]);
    }
}
