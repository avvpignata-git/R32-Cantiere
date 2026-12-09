use craft_jsonc::parse_bounded;
use serde_json::json;

#[test]
fn replacing_existing_scalar_preserves_all_other_bytes() {
    let source = "{\r\n  // Café 🧪\r\n  \"other\": [1, 2],\r\n  \"limit\": 41, // keep\r\n}\r\n";
    let edited = parse_bounded(source, false, 4096).unwrap().set(&["limit"], &json!(42)).unwrap();
    let (left, right) = source.split_once("41").unwrap();
    assert_eq!(edited, [left, "42", right].concat());
    assert!(parse_bounded(source, true, 4096).is_err());
    assert!(serde_json::from_str::<serde_json::Value>(source).is_err());
}

#[test]
fn strict_syntax_alone_does_not_enforce_unique_keys_or_root_presence() {
    let source = r#"{"limit": 1, "limit": 2}"#;
    let doc = parse_bounded(source, true, 4096).unwrap();
    assert_eq!(doc.get(&["limit"]), Some(json!(2)));
    assert_eq!(doc.to_value(), serde_json::from_str::<serde_json::Value>(source).unwrap());
    assert_eq!(doc.set(&["limit"], &json!(3)).unwrap(), r#"{"limit": 1, "limit": 3}"#);
    assert!(parse_bounded(" ", true, 4096).unwrap().root.is_none());
    assert!(serde_json::from_str::<serde_json::Value>(" ").is_err());
    assert!(parse_bounded("[]", true, 4096).is_err());
    assert!(serde_json::from_str::<serde_json::Value>("[]").is_ok());
}

use craft_jsonc::{Doc, Node, NodeKind};
use serde_json::Value;
use std::collections::BTreeSet;

const MAX_DOCUMENT: usize = 64 * 1024;
const MAX_REPLACEMENT: usize = 4 * 1024;
const MAX_DEPTH: usize = 32;

#[derive(Debug, PartialEq, Eq)]
enum Rejected { Limit, Syntax, MissingRoot, Duplicate, MissingPath, UnexpectedEdit }
fn unique(node: &Node, depth: usize) -> Result<(), Rejected> {
    if depth > MAX_DEPTH { return Err(Rejected::Limit); }
    match &node.kind {
        NodeKind::Object { members, .. } => {
            let mut keys = BTreeSet::new();
            for member in members {
                if !keys.insert(member.key.as_str()) { return Err(Rejected::Duplicate); }
                unique(&member.value, depth + 1)?;
            }
        }
        NodeKind::Array(nodes) => {
            for n in nodes { unique(n, depth + 1)?; }
        }
        NodeKind::Scalar(_) => {}
    }
    Ok(())
}

fn checked_doc(text: &str, strict: bool, cap: usize) -> Result<Doc, Rejected> {
    if text.len() > cap { return Err(Rejected::Limit); }
    let doc = parse_bounded(text, strict, cap).map_err(|_| Rejected::Syntax)?;
    unique(doc.root.as_ref().ok_or(Rejected::MissingRoot)?, 0)?;
    Ok(doc)
}

fn locate<'a>(doc: &'a Doc, path: &[&str]) -> Result<&'a Node, Rejected> {
    if path.is_empty() || path.len() > MAX_DEPTH { return Err(Rejected::MissingPath); }
    let mut node = doc.root.as_ref().ok_or(Rejected::MissingRoot)?;
    for segment in path {
        let NodeKind::Object { members, .. } = &node.kind else { return Err(Rejected::MissingPath); };
        node = &members.iter().find(|m| &m.key.as_str() == segment).ok_or(Rejected::MissingPath)?.value;
    }
    Ok(node)
}

/// Replace an existing value in memory. This is a syntax + byte-span contract, not schema
/// admission or a filesystem operation. The caller must handle schema, authorization and save.
fn edit(source: &str, strict: bool, path: &[&str], replacement: &str, budget: usize) -> Result<String, Rejected> {
    let budget = MAX_DOCUMENT.min(budget);
    if replacement.len() > MAX_REPLACEMENT { return Err(Rejected::Limit); }
    let before = checked_doc(source, strict, budget)?;
    let old = locate(&before, path)?;
    let value: Value = serde_json::from_str(replacement).map_err(|_| Rejected::Syntax)?;
    // The full value has already been parsed as one JSON value, so this envelope cannot
    // introduce another field. The span tree preserves object keys before Value normalizes them.
    let envelope = format!("{{\"r33\":{replacement}}}");
    let _ = checked_doc(&envelope, true, MAX_REPLACEMENT + 8)?;
    let edited = before.set(path, &value).map_err(|_| Rejected::UnexpectedEdit)?;
    let after = checked_doc(&edited, strict, budget)?;
    let new = locate(&after, path)?;
    if new.start != old.start
        || edited.as_bytes().get(..new.start) != source.as_bytes().get(..old.start)
        || edited.as_bytes().get(new.end..) != source.as_bytes().get(old.end..)
        || new.to_value() != value
    {
        return Err(Rejected::UnexpectedEdit);
    }
    Ok(edited)
}

#[test]
fn guarded_scalar_edit_is_exact_and_strict_matches_serde() {
    let config = "{\r\n  \"café🧪\": {\"n\": 41},\r\n  \"keep\": [true, false]\r\n}\r\n";
    let out = edit(config, true, &["café🧪", "n"], "42", MAX_DOCUMENT).unwrap();
    assert_eq!(out.as_bytes(), config.replace("41", "42").as_bytes());
    let mut expected = serde_json::from_str::<Value>(config).unwrap();
    expected["café🧪"]["n"] = json!(42);
    assert_eq!(serde_json::from_str::<Value>(&out).unwrap(), expected);
}

#[test]
fn multiline_and_comment_sensitive_edits_leave_surroundings_untouched() {
    let prefix = "{\r\n  // café\r\n  \"n\": ";
    let old = "{\r\n    \"a\": 1\r\n  }";
    let suffix = ", // unchanged 🧪\r\n  \"k\": \"x\",\r\n}\r\n";
    let source = [prefix, old, suffix].concat();
    let out = edit(&source, false, &["n"], r#"{"notes":["riga 1\nriga 2","é"],"value":9}"#, MAX_DOCUMENT).unwrap();
    assert!(out.starts_with(prefix) && out.ends_with(suffix));
    assert!(out.contains("riga 1\\nriga 2"));
    assert_eq!(out.bytes().filter(|x| *x == b'\n').count(), out.matches("\r\n").count());
    assert_eq!(parse_bounded(&out, false, MAX_DOCUMENT).unwrap().get(&["n"]),
               Some(json!({"notes":["riga 1\nriga 2","é"],"value":9})));
}

#[test]
fn duplicates_rejected_even_outside_target_or_in_escaped_keys() {
    for s in [r#"{"a":1,"a":2}"#, r#"{"a":1,"sub":[{"id":1,"\u0069d":2}]}"#] {
        assert_eq!(edit(s, true, &["a"], "3", MAX_DOCUMENT), Err(Rejected::Duplicate));
    }
    assert_eq!(edit(r#"{"a":1}"#, true, &["a"], r#"[{"c":1,"c":2}]"#, MAX_DOCUMENT), Err(Rejected::Duplicate));
}

#[test]
fn input_output_depth_and_existing_paths_are_bounded() {
    let src = r#"{"a":1}"#;
    assert_eq!(edit(src, true, &["a"], "3", src.len()-1), Err(Rejected::Limit));
    assert_eq!(edit(src, true, &["a"], "3", src.len()).as_deref(), Ok(r#"{"a":3}"#));
    assert_eq!(edit(src, true, &["a"], "100", src.len()), Err(Rejected::Limit));
    assert_eq!(edit(src, true, &["missing"], "3", MAX_DOCUMENT), Err(Rejected::MissingPath));
    assert_eq!(edit(src, true, &["a","deeper"], "3", MAX_DOCUMENT), Err(Rejected::MissingPath));
    assert_eq!(edit(src, true, &[], "3", MAX_DOCUMENT), Err(Rejected::MissingPath));
    assert_eq!(edit(" ", true, &["a"], "3", MAX_DOCUMENT), Err(Rejected::MissingRoot));
    assert_eq!(edit(src, true, &["a"], "true false", MAX_DOCUMENT), Err(Rejected::Syntax));
    assert_eq!(edit(src, true, &["a"], &" ".repeat(MAX_REPLACEMENT + 1), MAX_DOCUMENT), Err(Rejected::Limit));
    let deep = format!("{}0{}", "[".repeat(40), "]".repeat(40));
    assert_eq!(edit(src, true, &["a"], &deep, MAX_DOCUMENT), Err(Rejected::Limit));
}

#[test]
fn strict_syntax_of_supported_objects_matches_serde_on_samples() {
    for s in [r#"{"x":0}"#, r#"{"x":[true,null]}"#, r#"{"x":5e-2}"#, r#"{"x":01}"#,
              r#"{"x":NaN}"#, r#"{"x":"\uD800"}"#, r#"{"x":0,}"#, "{/* comment */\"x\":1}", "\u{feff}{\"x\":1}"] {
        let serde = serde_json::from_str::<Value>(s);
        let ours = checked_doc(s, true, MAX_DOCUMENT);
        assert_eq!(serde.is_ok(), ours.is_ok(), "{s}");
        if let (Ok(a), Ok(b)) = (serde, ours) { assert_eq!(a, b.to_value(), "{s}"); }
    }
}

#[test]
#[ignore = "release microbenchmark"]
fn overhead_microbench() {
    use std::{hint::black_box, time::Instant};
    for padding in [32, 32 * 1024] {
        let text = format!("{{\"n\":41,\"padding\":\"{}\"}}", "x".repeat(padding));
        let loops = 400;
        let mut baseline = Vec::new();
        let mut guarded = Vec::new();
        for r in 0..9 {
            for check in [r % 2 == 0, r % 2 != 0] {
                let t = Instant::now();
                for _ in 0..loops {
                    if check { black_box(edit(black_box(&text), true, &["n"], "42", MAX_DOCUMENT)).unwrap(); }
                    else { black_box(parse_bounded(black_box(&text), true, MAX_DOCUMENT).unwrap().set(&["n"], &json!(42))).unwrap(); }
                }
                (if check { &mut guarded } else { &mut baseline }).push(t.elapsed().as_nanos() / loops);
            }
        }
        baseline.sort_unstable();
        guarded.sort_unstable();
        println!("input_bytes={} baseline_median_ns={} guarded_median_ns={}", text.len(), baseline[4], guarded[4]);
    }
}
