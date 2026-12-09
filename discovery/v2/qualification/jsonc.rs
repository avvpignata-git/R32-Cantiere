use craft_jsonc::parse_bounded;
use serde_json::{Value,json};
use std::{hint::black_box,time::Instant};

#[test]
fn strict_values_and_byte_preservation() {
    let fixture=r#"{"n":1, "list":[false,null],"obj":{"x":"ok"}}"#;
    let baseline:Value=serde_json::from_str(fixture).unwrap();
    assert_eq!(parse_bounded(fixture,true,4096).unwrap().to_value(),baseline);
    let comments="{\n  // untouched\n  \"x\": 10,\n  \"y\": 20\n}\n";
    assert!(parse_bounded(comments,true,4096).is_err());
    assert_eq!(parse_bounded(comments,false,4096).unwrap().set(&["x"],&json!(99)).unwrap(),comments.replace("10","99"));
    assert!(parse_bounded(comments,false,8).is_err());
    let calls=25_000;
    for _ in 0..3 {
        let start=Instant::now();
        for _ in 0..calls{black_box(parse_bounded(black_box(fixture),true,4096).unwrap().to_value());}
        let observed=start.elapsed().as_nanos();
        let start=Instant::now();
        for _ in 0..calls{black_box(serde_json::from_str::<Value>(black_box(fixture)).unwrap());}
        println!("jsonc_n={calls} craft_wall_ns={observed} serde_wall_ns={}",start.elapsed().as_nanos());
    }
}
