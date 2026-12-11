// Initial differential check for the prospective timing trial. This reference
// covers only fixed valid text; common XML character checks are timed separately.
include!("xml_lexical.rs");

fn baseline_text(input: &str) -> String {
    let mut out = String::with_capacity(input.len());
    for c in input.chars() {
        let entity = match c {
            '&' => "&amp;",
            '<' => "&lt;",
            '>' => "&gt;",
            '\r' => "&#13;",
            _ => { out.push(c); continue; }
        };
        out.push_str(entity);
    }
    out
}

#[test]
fn same_output_with_plain_ascii_italian_and_markup() {
    for s in ["Un atto semplice.\n", "È un’altra ragione: € 10.", "<atto> & &amp;\r\nRiga 2"] {
        assert!(s.chars().all(is_xml_char));
        assert_eq!(esc(s), baseline_text(s));
    }
}
