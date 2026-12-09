use craft_anything_evidence::canonical_json;
use serde_json::Value;

#[test]
fn integral_float_remains_distinct_in_source_canonical_text() {
    let a: Value = serde_json::from_str(r#"{"n":1.0}"#).unwrap();
    let b: Value = serde_json::from_str(r#"{"n":1}"#).unwrap();
    assert_eq!(canonical_json(&a), r#"{"n":1.0}"#);
    assert_eq!(canonical_json(&b), r#"{"n":1}"#);
}

#[test]
fn id_covers_result_but_not_display_name_or_content_flag() {
    use craft_anything_evidence::Evidence;
    use serde_json::json;
    let mut record: Evidence = serde_json::from_value(json!({
        "id":"","subject":{"kind":"synthetic"},"operation":"fixture","params":{},
        "result":{"n":1},"summary":"test","confidence":"observed","authority":"our-run",
        "environment":{"clean_room":true,"engine":"fixture","host":"linux-x86_64"}
    })).unwrap();
    record.id = record.compute_id().unwrap();
    assert!(record.verify());
    record.summary = "another label".into();
    record.subject.name = Some("sample".into());
    record.carries_target_content = true;
    assert!(record.verify());
    record.result = json!({"n":1.0});
    assert!(!record.verify());
}

#[test]
fn utf16_sort_escapes_and_hash_match_an_independent_node_oracle_where_expected() {
    let source = std::env::var("R33_EVIDENCE_ORACLE").unwrap();
    let rows: Vec<Value> = serde_json::from_slice(&std::fs::read(source).unwrap()).unwrap();
    assert_eq!(rows.len(), 8);
    let mut ids = std::collections::BTreeMap::new();
    for row in rows {
        let v: Value = serde_json::from_str(row["input"].as_str().unwrap()).unwrap();
        let actual = canonical_json(&v);
        let hash = craft_anything_evidence::sha256_hex(actual.as_bytes());
        assert_eq!(actual == row["serialized"].as_str().unwrap(), row["matches"].as_bool().unwrap(), "{}", row["name"]);
        assert_eq!(hash == row["sha256"].as_str().unwrap(), row["matches"].as_bool().unwrap(), "{}", row["name"]);
        ids.insert(row["name"].as_str().unwrap().to_owned(), hash);
    }
    assert_eq!(ids["unicode-ordered"], ids["unicode-reordered"]);
    assert_ne!(ids["array-order"], ids["array-reordered"]);
}

#[test]
fn the_source_serializer_is_bounded_and_not_a_lossless_deep_representation() {
    let mut value = serde_json::json!("leaf");
    for _ in 0..513 { value = Value::Array(vec![value]); }
    let text = canonical_json(&value);
    assert!(!text.contains("leaf"));
    assert!(text.contains("null"));
}

#[test]
#[ignore = "release microbenchmark"]
fn hash_microbench() {
    use std::{hint::black_box,time::Instant};
    let small: Value = serde_json::from_str(r#"{"n":1,"tag":"synthetic"}"#).unwrap();
    let payload = serde_json::json!({"n":1,"tag":"é".repeat(8192)});
    for (name, data, loops) in [("small",small,1000),("unicode_16KiB",payload,200)] {
        let mut scores=Vec::new();
        for _ in 0..9 {
            let time=Instant::now();
            for _ in 0..loops {
                black_box(craft_anything_evidence::sha256_hex(canonical_json(black_box(&data)).as_bytes()));
            }
            scores.push(time.elapsed().as_nanos()/loops);
        }
        scores.sort_unstable();
        println!("{name}: canonical_plus_sha256_median_ns={}",scores[4]);
    }
}
