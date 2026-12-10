//! Experimental Rust selection transition. The caller validates ancestry first.
#[derive(Debug, Clone, PartialEq, Eq)]
struct Selection<'a> {
    root: &'a str,
    active: &'a str,
    version: u64,
    procedure: &'a str,
    decisions: &'a [&'a str],
}

#[derive(Debug, PartialEq, Eq)]
enum Refusal {
    Stale,
    DifferentTree,
    VersionOverflow,
}

fn select<'a>(
    state: &Selection<'a>,
    validated_root: &str,
    target: &'a str,
    expected: u64,
) -> Result<Selection<'a>, Refusal> {
    if expected != state.version {
        return Err(Refusal::Stale);
    }
    if validated_root != state.root {
        return Err(Refusal::DifferentTree);
    }
    if target == state.active {
        return Ok(state.clone());
    }
    Ok(Selection {
        active: target,
        version: expected.checked_add(1).ok_or(Refusal::VersionOverflow)?,
        ..state.clone()
    })
}

#[test]
fn switches_view_without_modifying_procedure_or_decision() {
    let a = Selection {
        root: "root",
        active: "a",
        version: 9,
        procedure: "r7",
        decisions: &["decision-1"],
    };
    let b = select(&a, "root", "b", 9).unwrap();
    assert_eq!((b.active, b.version), ("b", 10));
    assert_eq!((b.procedure, b.decisions), (a.procedure, a.decisions));
    assert_eq!(a.active, "a");
    assert_eq!(select(&b, "root", "a", 9), Err(Refusal::Stale));
}
