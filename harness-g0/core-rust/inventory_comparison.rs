//! Synthetic inventory comparison, independent of adapters and storage.
use std::collections::{BTreeMap, BTreeSet};

type Versions<'a> = BTreeSet<&'a str>;
type Rows<'a> = [(&'a str, Option<&'a str>)];

pub struct Inventory<'a> {
    pub source: &'a str,
    pub rows: &'a Rows<'a>,
}

#[derive(Debug, PartialEq, Eq)]
pub struct Change<'a> {
    pub name: &'a str,
    pub before: Option<Versions<'a>>,
    pub after: Option<Versions<'a>>,
}

#[derive(Debug, PartialEq, Eq)]
pub struct Comparison<'a> {
    pub sources: [&'a str; 2],
    pub changes: Vec<Change<'a>>,
    pub total: usize,
    pub truncated: bool,
}

#[derive(Debug, PartialEq, Eq)]
pub struct MissingSource;

fn index<'a>(rows: &Rows<'a>) -> BTreeMap<&'a str, Versions<'a>> {
    let mut result = BTreeMap::<_, Versions<'a>>::new();
    for &(name, version) in rows {
        let versions = result.entry(name).or_default();
        if let Some(version) = version.map(str::trim).filter(|value| !value.is_empty()) {
            versions.insert(version);
        }
    }
    result
}

pub fn compare<'a>(
    left: Inventory<'a>,
    right: Inventory<'a>,
    limit: usize,
) -> Result<Comparison<'a>, MissingSource> {
    if left.source.trim().is_empty() || right.source.trim().is_empty() {
        return Err(MissingSource);
    }

    let before = index(left.rows);
    let after = index(right.rows);
    let names: BTreeSet<_> = before.keys().chain(after.keys()).copied().collect();
    let mut changes = Vec::new();
    let mut total = 0;
    for name in names {
        let old = before.get(name);
        let new = after.get(name);
        if old != new {
            total += 1;
            if changes.len() < limit {
                changes.push(Change { name, before: old.cloned(), after: new.cloned() });
            }
        }
    }
    Ok(Comparison {
        sources: [left.source, right.source],
        changes,
        total,
        truncated: total > limit,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn keeps_known_versions_and_counts_past_the_limit() {
        for limit in 0..=2 {
            let left = Inventory {
                source: "fixture-a",
                rows: &[("z", Some("1")), ("a", Some("1")), ("a", None)],
            };
            let right = Inventory {
                source: "fixture-b",
                rows: &[("a", Some("2")), ("a", Some(" "))],
            };
            let result = compare(left, right, limit).unwrap();
            assert_eq!(result.sources, ["fixture-a", "fixture-b"]);
            assert_eq!(result.total, 2);
            assert_eq!(result.truncated, limit < 2);
            assert_eq!(result.changes.len(), limit);
            if let Some(change) = result.changes.first() {
                assert_eq!(change.name, "a");
                assert_eq!(change.before, Some(BTreeSet::from(["1"])));
                assert_eq!(change.after, Some(BTreeSet::from(["2"])));
            }
        }
    }

    #[test]
    fn rejects_missing_source() {
        let left = Inventory { source: "fixture-a", rows: &[] };
        let right = Inventory { source: " ", rows: &[] };
        assert_eq!(compare(left, right, 1), Err(MissingSource));
    }

    #[test]
    fn distinguishes_unknown_version_from_absent_entry() {
        let left = Inventory { source: "fixture-a", rows: &[("lib-a", None)] };
        let right = Inventory { source: "fixture-b", rows: &[("lib-b", Some(" "))] };
        let result = compare(left, right, 2).unwrap();
        assert_eq!(
            result.changes,
            vec![
                Change { name: "lib-a", before: Some(BTreeSet::new()), after: None },
                Change { name: "lib-b", before: None, after: Some(BTreeSet::new()) },
            ],
        );
        assert_eq!(result.total, 2);
    }
}
