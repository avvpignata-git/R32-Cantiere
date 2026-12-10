//! Experimental Rust selection, over the local project catalog only.
use std::collections::{BTreeMap, BTreeSet};

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Draft<'a> {
    pub project: &'a str,
    pub parent: Option<&'a str>,
}

pub type Catalog<'a> = BTreeMap<(&'a str, &'a str), Draft<'a>>;

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Selection<'a> {
    pub project: &'a str,
    pub root: &'a str,
    pub active: &'a str,
    pub version: u64,
    pub procedure: &'a str,
    pub decisions: &'a [&'a str],
}

#[derive(Debug, PartialEq, Eq)]
pub enum Refusal {
    Stale,
    DifferentTree,
    InvalidAncestry,
    DraftUnavailable,
    VersionOverflow,
}

fn identifier(value: &str) -> bool {
    !value.is_empty() && value.chars().take(129).count() <= 128
}

pub fn lineage<'a>(
    project: &'a str,
    records: &Catalog<'a>,
    tip: &'a str,
) -> Result<Vec<&'a str>, Refusal> {
    if !identifier(project) {
        return Err(Refusal::InvalidAncestry);
    }
    let mut ids = Vec::new();
    let mut seen = BTreeSet::new();
    let mut next = Some(tip);
    while let Some(id) = next {
        if !identifier(id) || ids.len() == 128 || !seen.insert(id) {
            return Err(Refusal::InvalidAncestry);
        }
        let draft = records
            .get(&(project, id))
            .filter(|entry| entry.project == project)
            .ok_or(Refusal::DraftUnavailable)?;
        ids.push(id);
        next = draft.parent;
    }
    ids.reverse();
    Ok(ids)
}

pub fn select<'a>(
    state: &Selection<'a>,
    records: &Catalog<'a>,
    target: &'a str,
    expected: u64,
) -> Result<Selection<'a>, Refusal> {
    if expected != state.version {
        return Err(Refusal::Stale);
    }
    let active = lineage(state.project, records, state.active)?;
    let candidate = lineage(state.project, records, target)?;
    if active.first() != Some(&state.root) || candidate.first() != Some(&state.root) {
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
fn rejects_increment_overflow_but_allows_idempotent_selection_at_maximum() {
    let a = Selection {
        project: "p", root: "root", active: "a", version: u64::MAX,
        procedure: "r7", decisions: &["decision-1"],
    };
    let records = Catalog::from([
        (("p", "root"), Draft { project: "p", parent: None }),
        (("p", "a"), Draft { project: "p", parent: Some("root") }),
        (("p", "b"), Draft { project: "p", parent: Some("root") }),
    ]);
    assert_eq!(select(&a, &records, "b", u64::MAX), Err(Refusal::VersionOverflow));
    assert_eq!(select(&a, &records, "a", u64::MAX), Ok(a));
}
