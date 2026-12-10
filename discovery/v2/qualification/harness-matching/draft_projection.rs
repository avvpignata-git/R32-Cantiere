//! Initial composition of a locally selected branch and the Rust context gate.
use super::{read_citation, Anchors, Catalog, Links, Selection, Snapshots};
use super::context_projection::{project_context, Extra, Layer, Projection, Stop};

fn draft_context<'a>(
    state: &Selection<'a>, records: &Catalog<'a>, links: &Links<'a>, anchors: &Anchors<'a>,
    snapshots: &Snapshots<'a>, layers: &[Layer<'a>; 7], abstracts: &[Extra<'a>], budget: usize,
    local_sha256: impl Fn(&[u8]) -> Option<String>,
    encode: impl Fn(&str, &[Layer<'a>; 7], &[Extra<'a>]) -> Option<Vec<u8>>,
) -> Result<Projection<'a>, Stop> {
    if abstracts.len() > 32 {
        return Err(Stop::InvalidInput);
    }
    let eligible: Vec<_> = abstracts.iter()
        .filter(|row| row.project == state.project && row.approved)
        .filter(|row| read_citation(state, records, links, anchors, snapshots, row.id,
                                    &local_sha256).is_some())
        .copied().collect();
    project_context(state.project, layers, &eligible, budget, encode)
}

#[test]
fn rust_projection_never_encodes_inactive_sibling_abstract() {
    use super::{LocalAnchor, LocalSnapshot};
    use super::context_projection::LAYERS;
    use super::work_selection::{select, Draft};
    const FIXTURE_DIGEST: &str = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";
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
        project: "p", document: "f", revision: "v1", digest: FIXTURE_DIGEST, start: 0, end: 4,
    })]);
    let snapshots = Snapshots::from([(("p", "f"), LocalSnapshot {
        project: "p", document: "f", revision: "v1", kind: "utf8-file", bytes: b"test source B",
    })]);
    let layers = std::array::from_fn(|i| Layer { kind: LAYERS[i],
        scope: if i < 3 { "studio" } else { "p" }, revision: "r1", text: "fixture" });
    let descriptions = [Extra { id: "ref-b", project: "p", approved: true,
                                priority: 12, abstract_text: "Sintesi B" }];
    let fixture_hash = |bytes: &[u8]| (bytes == b"test source B").then(|| FIXTURE_DIGEST.to_owned());
    let codec = |_: &str, _: &[Layer; 7], rows: &[Extra]| {
        Some(rows.first().map_or_else(|| b"base".to_vec(), |r| r.abstract_text.as_bytes().to_vec()))
    };
    let b = select(&a, &records, "b", 0).unwrap();
    let run = |state: &Selection<'static>| draft_context(state, &records, &links, &anchors, &snapshots,
                                               &layers, &descriptions, 4096, fixture_hash, codec);
    assert_eq!(run(&a).unwrap().wire, Some(b"base".to_vec()));
    assert_eq!(run(&b).unwrap().wire, Some("Sintesi B".as_bytes().to_vec()));
}
