use craft_anything_evidence::{canonical_json,sha256_hex,Evidence};
use serde_json::{json,from_value};

#[test]
fn canonical_fixture_and_identity_limit() {
    let data=json!({"\u{e000}":1,"\u{10000}":2,"a":3});
    let oracle=r#"{"a":3,"𐀀":2,"":1}"#;
    assert_eq!(canonical_json(&data),oracle);
    assert_eq!(sha256_hex(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
    let mut row:Evidence=from_value(json!({"id":"","subject":{"kind":"synthetic"},"operation":"fixture","params":{},"result":{"v":1},"summary":"test","confidence":"observed","authority":"our-run","environment":{"clean_room":true,"engine":"fixture","host":"linux-x86_64"}})).unwrap();
    let baseline=row.compute_id().unwrap();
    row.summary="another label".into();
    row.carries_target_content=true;
    row.subject.name=Some("file".into());
    assert_eq!(row.compute_id().unwrap(),baseline);
    row.result=json!({"v":2});
    row.id=row.compute_id().unwrap();
    println!("CRAFT_T16_JSON={}", serde_json::to_string(&row).unwrap());
    assert_ne!(row.compute_id().unwrap(),baseline);
    let calls=30_000;
    for _ in 0..3 {
        let start=std::time::Instant::now();
        for _ in 0..calls {std::hint::black_box(row.compute_id().unwrap());}
        println!("evidence_n={calls} craft_wall_ns={}",start.elapsed().as_nanos());
    }
}
