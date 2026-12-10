//! First integration fixture for branch-scoped citations. No I/O.
mod source_slice;
mod work_selection;

use std::collections::BTreeMap;
use work_selection::{lineage, Catalog, Selection};

#[derive(Debug)]
struct LocalAnchor<'a> {
    document: &'a str,
    revision: &'a str,
    start: usize,
    end: usize,
}

#[derive(Debug)]
struct LocalSnapshot<'a> {
    revision: &'a str,
    bytes: &'a [u8],
}

type Links<'a> = BTreeMap<(&'a str, &'a str), &'a [&'a str]>;
type Anchors<'a> = BTreeMap<(&'a str, &'a str), LocalAnchor<'a>>;
type Snapshots<'a> = BTreeMap<(&'a str, &'a str), LocalSnapshot<'a>>;

fn read_locally_verified<'a>(
    state: &Selection<'a>, records: &Catalog<'a>, links: &Links<'a>,
    anchors: &Anchors<'a>, snapshots: &Snapshots<'a>, id: &'a str,
) -> Option<&'a str> {
    // All maps in this fixture are supplied by local trusted code. Before
    // real use a separate verifier must bind immutable bytes and digest.
    let path = lineage(state.project, records, state.active).ok()?;
    if path.first() != Some(&state.root)
        || !path.iter().any(|tip| links.get(&(state.project, tip))
                           .is_some_and(|ids| ids.contains(&id))) {
        return None;
    }
    let anchor = anchors.get(&(state.project, id))?;
    let snapshot = snapshots.get(&(state.project, anchor.document))?;
    if snapshot.revision != anchor.revision {
        return None;
    }
    source_slice::checked_passage(snapshot.bytes, anchor.start, anchor.end)
}

#[test]
fn sibling_quote_is_unavailable_until_local_selection_changes() {
    use work_selection::{select, Draft};
    let a = Selection {
        project: "p", root: "root", active: "a", version: 0,
        procedure: "r1", decisions: &["decision-1"],
    };
    let records = Catalog::from([
        (("p", "root"), Draft { project: "p", parent: None }),
        (("p", "a"), Draft { project: "p", parent: Some("root") }),
        (("p", "b"), Draft { project: "p", parent: Some("root") }),
    ]);
    let links = Links::from([(("p", "b"), &["ref-b"][..])]);
    let anchors = Anchors::from([(("p", "ref-b"), LocalAnchor {
        document: "f", revision: "v1", start: 5, end: 9,
    })]);
    let snapshots = Snapshots::from([(("p", "f"), LocalSnapshot {
        revision: "v1", bytes: "nota\nÈ B\nfine".as_bytes(),
    })]);
    assert_eq!(read_locally_verified(&a, &records, &links, &anchors, &snapshots, "ref-b"), None);
    let b = select(&a, &records, "b", 0).unwrap();
    assert_eq!(read_locally_verified(&b, &records, &links, &anchors, &snapshots, "ref-b"), Some("È B"));
    assert_eq!(a.decisions, b.decisions);
}
