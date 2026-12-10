//! Experimental branch- and version-scoped citation read. No external I/O here.
mod source_slice;
mod work_selection;

use std::collections::BTreeMap;
use work_selection::{lineage, Catalog, Selection};

#[derive(Debug)]
struct LocalAnchor<'a> {
    project: &'a str,
    document: &'a str,
    revision: &'a str,
    digest: &'a str,
    start: usize,
    end: usize,
}

#[derive(Debug)]
struct LocalSnapshot<'a> {
    project: &'a str,
    document: &'a str,
    revision: &'a str,
    kind: &'a str,
    bytes: &'a [u8],
}

type Links<'a> = BTreeMap<(&'a str, &'a str), &'a [&'a str]>;
type Anchors<'a> = BTreeMap<(&'a str, &'a str), LocalAnchor<'a>>;
type Snapshots<'a> = BTreeMap<(&'a str, &'a str), LocalSnapshot<'a>>;

fn read_citation<'a>(
    state: &Selection<'a>, records: &Catalog<'a>, links: &Links<'a>,
    anchors: &Anchors<'a>, snapshots: &Snapshots<'a>, id: &'a str,
    local_sha256: impl FnOnce(&[u8]) -> Option<String>,
) -> Option<&'a str> {
    // All maps and the verifier come from locally configured trusted code.
    // The external request supplies only an ID, never paths/digests/metadata.
    if id.is_empty() || id.chars().take(129).count() > 128 {
        return None;
    }
    let path = lineage(state.project, records, state.active).ok()?;
    if path.first() != Some(&state.root)
        || !path.iter().any(|tip| links.get(&(state.project, tip))
                           .is_some_and(|ids| ids.contains(&id))) {
        return None;
    }
    let anchor = anchors.get(&(state.project, id))?;
    let snapshot = snapshots.get(&(state.project, anchor.document))?;
    if anchor.project != state.project
        || (snapshot.project, snapshot.document, snapshot.revision)
            != (state.project, anchor.document, anchor.revision)
        || snapshot.kind != "utf8-file"
        || !is_lower_sha256(anchor.digest)
    {
        return None;
    }
    let passage = source_slice::checked_passage(snapshot.bytes, anchor.start, anchor.end)?;
    (local_sha256(snapshot.bytes)?.as_str() == anchor.digest).then_some(passage)
}

fn is_lower_sha256(value: &str) -> bool {
    value.len() == 64 && value.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b))
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::{io::Write, process::{Command, Stdio}};
    use work_selection::{select, Draft};

    // Test harness only: a fixed Linux executable, no shell, paths or model
    // arguments. Bounded bytes travel over stdin. Not a runtime dependency.
    fn gnu_sha256(input: &[u8]) -> Option<String> {
        let mut child = Command::new("/usr/bin/sha256sum")
            .arg("-").env_clear().env("LC_ALL", "C")
            .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null())
            .spawn().ok()?;
        let sent = child.stdin.take()?.write_all(input).is_ok();
        let reply = child.wait_with_output().ok()?;
        if !sent || !reply.status.success() {
            return None;
        }
        let line = String::from_utf8(reply.stdout).ok()?;
        let digest = line.strip_suffix("  -\n")?;
        is_lower_sha256(digest).then(|| digest.to_owned())
    }

    const SOURCE: &[u8] = "nota\nÈ B\nfine".as_bytes();
    // Independently computed via Python hashlib on SOURCE, not the Rust process.
    const HASH: &str = "ad05003b7500c2299985f7bc32a5077b5d7f227f8d499a565915526ff57c41fe";
    const STATE: Selection<'static> = Selection {
        project: "p", root: "root", active: "a", version: 0,
        procedure: "r1", decisions: &["decision-1"],
    };
    type Setup = (Catalog<'static>, Links<'static>, Anchors<'static>, Snapshots<'static>);

    fn fixture() -> Setup {
        let records = Catalog::from([
            (("p", "root"), Draft { project: "p", parent: None }),
            (("p", "a"), Draft { project: "p", parent: Some("root") }),
            (("p", "b"), Draft { project: "p", parent: Some("root") }),
        ]);
        let links = Links::from([(("p", "root"), &["common"][..]), (("p", "b"), &["ref-b"][..])]);
        let anchors = Anchors::from([
            (("p", "ref-b"), LocalAnchor {
                project: "p", document: "f", revision: "v1", digest: HASH, start: 5, end: 9,
            }),
            (("p", "common"), LocalAnchor {
                project: "p", document: "f", revision: "v1", digest: HASH, start: 0, end: 4,
            }),
        ]);
        let snapshots = Snapshots::from([(("p", "f"), LocalSnapshot {
            project: "p", document: "f", revision: "v1", kind: "utf8-file", bytes: SOURCE,
        })]);
        (records, links, anchors, snapshots)
    }

    fn get(f: &Setup, state: &Selection<'static>, id: &'static str) -> Option<&'static str> {
        read_citation(state, &f.0, &f.1, &f.2, &f.3, id, gnu_sha256)
    }

    #[test]
    fn sibling_quote_is_unavailable_until_local_selection_changes() {
        let f = fixture();
        assert_eq!(get(&f, &STATE, "ref-b"), None);
        let b = select(&STATE, &f.0, "b", 0).unwrap();
        assert_eq!(get(&f, &b, "ref-b"), Some("È B"));
        assert_eq!(STATE.decisions, b.decisions);
    }

    #[test]
    fn root_quote_is_shared_and_hash_is_independently_reproduced() {
        let f = fixture();
        let b = select(&STATE, &f.0, "b", 0).unwrap();
        assert_eq!(gnu_sha256(SOURCE).as_deref(), Some(HASH));
        assert_eq!(get(&f, &STATE, "common"), Some("nota"));
        assert_eq!(get(&f, &b, "common"), Some("nota"));
    }

    #[test]
    fn content_changed_at_same_revision_is_refused_even_outside_passage() {
        let mut f = fixture();
        f.3.get_mut(&("p", "f")).unwrap().bytes = "nota\nÈ B\naltro".as_bytes();
        assert_eq!(get(&f, &STATE, "common"), None);
    }

    #[test]
    fn stale_revision_and_mislabeled_metadata_are_refused_pre_hash() {
        let mut f = fixture();
        for (project, document, revision, kind) in [
            ("p", "f", "v2", "utf8-file"), ("q", "f", "v1", "utf8-file"),
            ("p", "foreign", "v1", "utf8-file"), ("p", "f", "v1", "pdf-page"),
        ] {
            f.3.insert(("p", "f"), LocalSnapshot { project, document, revision, kind, bytes: SOURCE });
            assert_eq!(read_citation(&STATE, &f.0, &f.1, &f.2, &f.3, "common",
                                     |_| panic!("unexpected hash")), None);
        }
    }

    #[test]
    fn foreign_anchor_and_invalid_digest_are_never_used() {
        let mut f = fixture();
        f.2.get_mut(&("p", "common")).unwrap().project = "q";
        assert_eq!(get(&f, &STATE, "common"), None);
        let row = f.2.get_mut(&("p", "common")).unwrap();
        row.project = "p";
        row.digest = "not-a-digest";
        assert_eq!(get(&f, &STATE, "common"), None);
    }

    #[test]
    fn unavailable_verifier_and_unknown_id_fail_closed() {
        let f = fixture();
        assert_eq!(read_citation(&STATE, &f.0, &f.1, &f.2, &f.3, "common", |_| None), None);
        for id in ["", "../common", "f", "unknown"] {
            assert_eq!(read_citation(&STATE, &f.0, &f.1, &f.2, &f.3, id,
                                     |_| panic!("unexpected hash")), None);
        }
    }
}
