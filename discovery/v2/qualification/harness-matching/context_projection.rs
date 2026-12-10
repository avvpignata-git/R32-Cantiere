//! Initial Rust gate for the seven mandatory context layers.
//! The caller supplies the sized wire encoder; this is not a JSON codec.
const LAYERS: [&str; 7] = [
    "studio_rules", "specialist_skills", "practice_area_rules", "project_overview",
    "issue", "evidence_refs", "current_task",
];

#[derive(Debug, Clone, Copy)]
struct Layer<'a> {
    kind: &'a str,
    scope: &'a str,
    revision: &'a str,
    text: &'a str,
}

#[derive(Debug, PartialEq, Eq)]
enum Stop {
    InvalidInput,
    EncoderUnavailable,
    TooLarge { needed: usize },
}

fn id(value: &str) -> bool {
    let bytes = value.as_bytes();
    (1..=64).contains(&bytes.len())
        && (bytes[0].is_ascii_lowercase() || bytes[0].is_ascii_digit())
        && bytes.iter().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit()
                           || b"_.-".contains(b))
}

fn mandatory_wire(
    project: &str, layers: &[Layer<'_>; 7], budget: usize,
    encode: impl FnOnce(&[Layer<'_>; 7]) -> Option<Vec<u8>>,
) -> Result<Vec<u8>, Stop> {
    if !id(project) || project == "studio" || !(1..=65536).contains(&budget)
        || layers.iter().zip(LAYERS).enumerate().any(|(i, (row, label))| {
            row.kind != label || row.scope != if i < 3 { "studio" } else { project }
                || !id(row.revision) || !(1..=4096).contains(&row.text.len())
        })
    {
        return Err(Stop::InvalidInput);
    }
    let wire = encode(layers).filter(|bytes| !bytes.is_empty()).ok_or(Stop::EncoderUnavailable)?;
    if wire.len() > budget {
        return Err(Stop::TooLarge { needed: wire.len() });
    }
    Ok(wire)
}

#[test]
fn keep_all_seven_or_refuse_at_exact_wire_boundary() {
    let layers = std::array::from_fn(|i| Layer {
        kind: LAYERS[i], scope: if i < 3 { "studio" } else { "demo-a" },
        revision: "v1", text: "È",
    });
    let lab_codec = |rows: &[Layer<'_>; 7]| Some(
        rows.iter().flat_map(|r| r.text.as_bytes().iter().copied()).collect()
    );
    let wire = "È".repeat(7).into_bytes();
    assert_eq!(mandatory_wire("demo-a", &layers, 14, lab_codec), Ok(wire));
    assert_eq!(mandatory_wire("demo-a", &layers, 13, lab_codec),
               Err(Stop::TooLarge { needed: 14 }));
    let mut invalid = layers;
    invalid[6].scope = "another-project";
    assert_eq!(mandatory_wire("demo-a", &invalid, 14, |_| panic!("unexpected encode")),
               Err(Stop::InvalidInput));
}
