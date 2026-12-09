use craft_jsonc::parse_bounded;
use serde_json::json;

#[test]
fn replacing_existing_scalar_preserves_all_other_bytes() {
    let source = "{\r\n  // Café 🧪\r\n  \"other\": [1, 2],\r\n  \"limit\": 41, // keep\r\n}\r\n";
    let edited = parse_bounded(source, false, 4096).unwrap().set(&["limit"], &json!(42)).unwrap();
    let (left, right) = source.split_once("41").unwrap();
    assert_eq!(edited, [left, "42", right].concat());
    assert!(parse_bounded(source, true, 4096).is_err());
    assert!(serde_json::from_str::<serde_json::Value>(source).is_err());
}
