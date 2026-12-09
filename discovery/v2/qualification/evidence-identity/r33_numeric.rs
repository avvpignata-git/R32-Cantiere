use craft_anything_evidence::canonical_json;
use serde_json::Value;

#[test]
fn integral_float_remains_distinct_in_source_canonical_text() {
    let a: Value = serde_json::from_str(r#"{"n":1.0}"#).unwrap();
    let b: Value = serde_json::from_str(r#"{"n":1}"#).unwrap();
    assert_eq!(canonical_json(&a), r#"{"n":1.0}"#);
    assert_eq!(canonical_json(&b), r#"{"n":1}"#);
}
