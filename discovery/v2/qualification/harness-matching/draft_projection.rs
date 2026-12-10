//! Test-only composition of local draft, citation checks and context projection.
use super::{read_citation, Anchors, Catalog, Links, Selection, Snapshots};
use super::context_projection::{id, project_context, validate_base, Extra, Layer, Projection, Stop};
use super::work_selection::lineage;
use std::collections::BTreeSet;

#[derive(Debug, PartialEq, Eq)]
struct DraftProjection<'a> {
    context: Projection<'a>,
    unavailable_link_count: usize,
}

fn draft_context<'a>(
    state: &Selection<'a>, records: &Catalog<'a>, links: &Links<'a>, anchors: &Anchors<'a>,
    snapshots: &Snapshots<'a>, base: &[Layer<'a>; 6], abstracts: &[Extra<'a>], budget: usize,
    local_sha256: impl Fn(&[u8]) -> Option<String>,
    encode: impl Fn(&str, &[Layer<'_>; 7], &[Extra<'a>]) -> Option<Vec<u8>>,
) -> Result<DraftProjection<'a>, Stop> {
    let source_revision = format!("draft-{}", state.version);
    let sources = Layer {
        kind: "evidence_refs", scope: state.project, revision: &source_revision,
        text: "Usare solo le fonti della bozza attiva elencate fra i materiali facoltativi.",
    };
    let layers = [base[0], base[1], base[2], base[3], base[4], sources, base[5]];
    validate_base(state.project, &layers, budget)?;
    if abstracts.len() > 32 {
        return Err(Stop::InvalidInput);
    }

    let path = lineage(state.project, records, state.active).map_err(|_| Stop::InvalidInput)?;
    if path.first() != Some(&state.root) {
        return Err(Stop::InvalidInput);
    }
    let mut linked = BTreeSet::new();
    for tip in path {
        let local_ids = links.get(&(state.project, tip)).copied().unwrap_or(&[]);
        if local_ids.len() > 32 || local_ids.iter().any(|key| !id(key)) {
            return Err(Stop::InvalidInput);
        }
        linked.extend(local_ids.iter().copied());
        if linked.len() > 32 {
            return Err(Stop::InvalidInput);
        }
    }

    let mut candidates = Vec::new();
    let mut unavailable_link_count = 0;
    for key in linked {
        let mut matched = abstracts.iter()
            .filter(|row| row.project == state.project && row.id == key && row.approved);
        let Some(row) = matched.next() else {
            unavailable_link_count += 1;
            continue;
        };
        if matched.next().is_some() || !(0..=100).contains(&row.priority)
            || !(1..=4096).contains(&row.abstract_text.len()) {
            return Err(Stop::InvalidInput);
        }
        candidates.push(*row);
    }

    let eligible: Vec<_> = candidates.into_iter().filter(|row| {
        let available = read_citation(state, records, links, anchors, snapshots, row.id,
                                      &local_sha256).is_some();
        if !available {
            unavailable_link_count += 1;
        }
        available
    }).collect();
    let context = project_context(state.project, &layers, &eligible, budget, encode)?;
    Ok(DraftProjection { context, unavailable_link_count })
}

#[cfg(test)]
mod tests {
    use super::*;
    use super::super::{LocalAnchor, LocalSnapshot};
    use super::super::tests::gnu_sha256;
    use super::super::work_selection::{select, Draft};

    const SOURCE: &[u8] = "nota\nÈ B\nfine".as_bytes();
    const HASH: &str = "ad05003b7500c2299985f7bc32a5077b5d7f227f8d499a565915526ff57c41fe";
    const A: Selection<'static> = Selection {
        project: "p", root: "root", active: "a", version: 0,
        procedure: "r1", decisions: &["decision-1"],
    };
    type Setup = (Catalog<'static>, Links<'static>, Anchors<'static>, Snapshots<'static>, Vec<Extra<'static>>);
    const RUST_BASE: [Layer<'static>; 6] = [
        Layer { kind: "studio_rules", scope: "studio", revision: "r1", text: "regola" },
        Layer { kind: "specialist_skills", scope: "studio", revision: "r1", text: "competenza" },
        Layer { kind: "practice_area_rules", scope: "studio", revision: "r1", text: "materia" },
        Layer { kind: "project_overview", scope: "p", revision: "r1", text: "progetto" },
        Layer { kind: "issue", scope: "p", revision: "r1", text: "quesito" },
        Layer { kind: "current_task", scope: "p", revision: "r1", text: "incarico" },
    ];

    fn fixture() -> Setup {
        let records = Catalog::from([
            (("p", "root"), Draft { project: "p", parent: None }),
            (("p", "a"), Draft { project: "p", parent: Some("root") }),
            (("p", "b"), Draft { project: "p", parent: Some("root") }),
        ]);
        let links = Links::from([(("p", "root"), &["common"][..]), (("p", "b"), &["ref-b", "common"])]);
        let anchors = Anchors::from([
            (("p", "ref-b"), LocalAnchor {
                project: "p", document: "f", revision: "v1", digest: HASH, start: 5, end: 9,
            }),
            (("p", "common"), LocalAnchor {
                project: "p", document: "common-doc", revision: "v1", digest: HASH, start: 0, end: 4,
            }),
        ]);
        let snapshots = Snapshots::from([(("p", "f"), LocalSnapshot {
            project: "p", document: "f", revision: "v1", kind: "utf8-file", bytes: SOURCE,
        }), (("p", "common-doc"), LocalSnapshot {
            project: "p", document: "common-doc", revision: "v1", kind: "utf8-file", bytes: SOURCE,
        })]);
        let items = vec![
            Extra { id: "ref-b", project: "p", approved: true, priority: 12, abstract_text: "Sintesi B" },
            Extra { id: "common", project: "p", approved: true, priority: 12, abstract_text: "Fonte comune" },
        ];
        (records, links, anchors, snapshots, items)
    }

    fn lab_encoder(_: &str, layers: &[Layer<'_>; 7], rows: &[Extra<'_>]) -> Option<Vec<u8>> {
        assert_eq!(layers[5].kind, "evidence_refs");
        assert_eq!(layers[5].scope, "p");
        let text = rows.iter().map(|r| r.abstract_text).collect::<Vec<_>>().join("|");
        Some(format!("{}:{text}", layers[5].revision).into_bytes())
    }

    fn run(f: &Setup, state: &Selection<'static>, budget: usize) -> DraftProjection<'static> {
        draft_context(state, &f.0, &f.1, &f.2, &f.3, &RUST_BASE, &f.4,
                      budget, gnu_sha256, lab_encoder).unwrap()
    }

    #[test]
    fn switch_reads_only_active_sources_and_inherits_common_once() {
        let f = fixture();
        let b = select(&A, &f.0, "b", 0).unwrap();
        let saved = b.clone();
        let p = run(&f, &A, 1024);
        assert_eq!(p.context.wire, Some(b"draft-0:Fonte comune".to_vec()));
        assert_eq!(p.unavailable_link_count, 0);
        let q = run(&f, &b, 1024);
        assert_eq!(q.context.wire, Some(b"draft-1:Fonte comune|Sintesi B".to_vec()));
        assert_eq!(q.unavailable_link_count, 0);
        assert_eq!(saved, b);
        assert_eq!(b.decisions, A.decisions);
        assert_eq!(b.procedure, A.procedure);
    }

    #[test]
    fn stale_foreign_unapproved_or_changed_source_never_reaches_wire_or_audit_by_id() {
        for kind in ["stale", "foreign", "unapproved", "changed"] {
            let mut f = fixture();
            let b = select(&A, &f.0, "b", 0).unwrap();
            let snap = f.3.get_mut(&("p", "f")).unwrap();
            match kind {
                "stale" => snap.revision = "v2",
                "foreign" => snap.project = "q",
                "unapproved" => f.4[0].approved = false,
                "changed" => snap.bytes = b"nota\nA B\nfine",
                _ => unreachable!(),
            }
            let p = run(&f, &b, 1024);
            assert_eq!(p.context.wire, Some(b"draft-1:Fonte comune".to_vec()), "{kind}");
            assert_eq!(p.context.omitted_for_budget, Vec::<&str>::new(), "{kind}");
            assert_eq!(p.unavailable_link_count, 1, "{kind}");
        }
    }

    #[test]
    fn bad_base_or_tree_never_reaches_verifier_or_encoder() {
        let f = fixture();
        let mut base = RUST_BASE;
        base[5].kind = "evidence_refs";
        for (supplied, state) in [
            (base, A),
            (RUST_BASE, Selection { root: "other", ..A }),
            (RUST_BASE, Selection { project: "other", ..A }),
        ] {
            assert_eq!(draft_context(&state, &f.0, &f.1, &f.2, &f.3, &supplied, &f.4, 1024,
                                     |_| panic!("unexpected hash"), |_,_,_| panic!("unexpected encode")),
                       Err(Stop::InvalidInput));
        }
    }

    #[test]
    fn audit_mentions_only_available_active_ids_omitted_to_fit() {
        let f = fixture();
        let result = run(&f, &A, 8);
        assert_eq!(result.context.wire, Some(b"draft-0:".to_vec()));
        assert_eq!(result.context.omitted_for_budget, vec!["common"]);
        assert_eq!(result.unavailable_link_count, 0);
        assert!(run(&f, &A, 7).context.wire.is_none());
    }
}
