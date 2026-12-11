//! Byte-bounded context selection with a locally chosen trusted wire encoder.
//! No JSON codec, file retrieval, network or provider dependency.
use std::collections::BTreeSet;

pub const LAYERS: [&str; 7] = [
    "studio_rules", "specialist_skills", "practice_area_rules", "project_overview",
    "issue", "evidence_refs", "current_task",
];

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Layer<'a> {
    pub kind: &'a str,
    pub scope: &'a str,
    pub revision: &'a str,
    pub text: &'a str,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Extra<'a> {
    pub id: &'a str,
    pub project: &'a str,
    pub approved: bool,
    pub priority: i32,
    pub abstract_text: &'a str,
}

#[derive(Debug, PartialEq, Eq)]
pub enum Stop {
    InvalidInput,
    EncoderUnavailable,
}

#[derive(Debug, PartialEq, Eq)]
pub struct Projection<'a> {
    pub wire: Option<Vec<u8>>,
    pub mandatory_bytes: usize,
    pub omitted_for_budget: Vec<&'a str>,
    pub not_eligible_count: usize,
}

pub fn id(value: &str) -> bool {
    let bytes = value.as_bytes();
    (1..=64).contains(&bytes.len())
        && (bytes[0].is_ascii_lowercase() || bytes[0].is_ascii_digit())
        && bytes.iter().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit()
                           || b"_.-".contains(b))
}

pub fn validate_base(project: &str, layers: &[Layer<'_>; 7], budget: usize) -> Result<(), Stop> {
    if !id(project) || project == "studio" || !(1..=65536).contains(&budget)
        || layers.iter().zip(LAYERS).enumerate().any(|(i, (row, label))| {
            row.kind != label || row.scope != if i < 3 { "studio" } else { project }
                || !id(row.revision) || !(1..=4096).contains(&row.text.len())
        }) {
        return Err(Stop::InvalidInput);
    }
    Ok(())
}

pub fn project_context<'a, 'l>(
    project: &str, layers: &[Layer<'l>; 7], extras: &[Extra<'a>], budget: usize,
    encode: impl Fn(&str, &[Layer<'l>; 7], &[Extra<'a>]) -> Option<Vec<u8>>,
) -> Result<Projection<'a>, Stop> {
    project_context_fit(project, layers, extras, budget, encode, |_| true)
}

// An additional transport can reject a fully serialized candidate without
// confusing size rejection with an unavailable encoder. No condition may
// recover an already rejected candidate or truncate any string.
pub fn project_context_fit<'a, 'l>(
    project: &str, layers: &[Layer<'l>; 7], extras: &[Extra<'a>], budget: usize,
    encode: impl Fn(&str, &[Layer<'l>; 7], &[Extra<'a>]) -> Option<Vec<u8>>,
    fits: impl Fn(&[u8]) -> bool,
) -> Result<Projection<'a>, Stop> {
    validate_base(project, layers, budget)?;
    if extras.len() > 32 {
        return Err(Stop::InvalidInput);
    }
    let mut ids = BTreeSet::new();
    let mut eligible = Vec::new();
    for row in extras {
        if row.project != project || !row.approved {
            continue;
        }
        if !id(row.id) || !ids.insert(row.id) || !(0..=100).contains(&row.priority)
            || !(1..=4096).contains(&row.abstract_text.len()) {
            return Err(Stop::InvalidInput);
        }
        eligible.push(*row);
    }
    eligible.sort_unstable_by_key(|row| (row.priority, row.id));
    let not_eligible_count = extras.len() - eligible.len();
    let encode_view = |items: &[Extra<'a>]| {
        encode(project, layers, items).filter(|bytes| !bytes.is_empty()).ok_or(Stop::EncoderUnavailable)
    };
    let mut wire = encode_view(&[])?;
    let mandatory_bytes = wire.len();
    if mandatory_bytes > budget || !fits(&wire) {
        return Ok(Projection { wire: None, mandatory_bytes, not_eligible_count,
            omitted_for_budget: eligible.into_iter().map(|row| row.id).collect() });
    }
    let mut admitted = Vec::new();
    let mut omitted_for_budget = Vec::new();
    for row in eligible {
        admitted.push(row);
        let candidate = encode_view(&admitted)?;
        if candidate.len() > budget || !fits(&candidate) {
            omitted_for_budget.push(row.id);
            admitted.pop();
        } else {
            wire = candidate;
        }
    }
    Ok(Projection { wire: Some(wire), mandatory_bytes, omitted_for_budget, not_eligible_count })
}

#[test]
fn unavailable_encoder_never_returns_partial_packet() {
    let layers = std::array::from_fn(|i| Layer {
        kind: LAYERS[i], scope: if i < 3 { "studio" } else { "demo-a" },
        revision: "v1", text: "È",
    });
    let items = [Extra { id: "extra", project: "demo-a", approved: true, priority: 0,
                         abstract_text: "un testo" }];
    assert_eq!(project_context("demo-a", &layers, &items, 128, |_, _, admitted| {
        if admitted.is_empty() { Some(vec![1]) } else { None }
    }), Err(Stop::EncoderUnavailable));
}
