// R33 proof: preflight source fidelity before using upstream XML escaping.
include!("xml_lexical.rs");

const MAX_RAW_BYTES: usize = 4096;

fn literal_xml(text: &str, attribute: &str) -> Option<String> {
    let len = text.len().checked_add(attribute.len())?;
    if len > MAX_RAW_BYTES || !text.chars().chain(attribute.chars()).all(is_xml_char) {
        return None;
    }
    Some(format!("<citazione etichetta=\"{}\">{}</citazione>", esc_attr(attribute), esc(text)))
}

#[test]
fn rejects_every_xml_invalid_control_or_bmp_noncharacter_before_output() {
    let invalid = (0..32).filter(|n| ![9, 10, 13].contains(n)).chain([0xfffe, 0xffff]);
    for n in invalid {
        let field = format!("prima{}dopo", char::from_u32(n).unwrap());
        assert_eq!(literal_xml(&field, "ok"), None);
        assert_eq!(literal_xml("ok", &field), None);
    }
    // Upstream alone drops XML-incompatible characters rather than reporting them.
    assert_eq!(esc("a\0b"), "ab");
    assert_eq!(esc_attr("a\0b"), "ab");
}

#[test]
fn bound_checks_utf8_bytes_across_both_fields() {
    let text = "é".repeat(2047);
    assert!(literal_xml(&text, "é").is_some());
    assert!(literal_xml(&text, "é!").is_none());
    assert!(literal_xml("", &"a".repeat(4097)).is_none());
}

#[test]
fn empty_values_remain_empty() {
    assert_eq!(literal_xml("", "").as_deref(), Some("<citazione etichetta=\"\"></citazione>"));
}

fn main() {
    print!("<prove>");
    for (text, attribute) in [
        ("È <qui> & là.\r\nRiga 2.", "  voce\t\"citata\"\nterza\rfine  "),
        ("É|E\u{301}|🙂", "e\u{301}|é|🙂"),
        ("&amp; &#13; &quot; ]]> \"testo\"", "&amp; &#9; <fonte> 'nota'"),
        ("", ""),
        ("Testo ordinario.", "fonte 1"),
        ("é\t\n\r", "é\t\n\r"),
    ] {
        print!("{}", literal_xml(text, attribute).unwrap());
    }
    print!("</prove>");
}
