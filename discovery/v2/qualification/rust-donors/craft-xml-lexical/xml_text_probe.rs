// R33 proof: preflight source fidelity before using upstream XML escaping.
include!("xml_lexical.rs");

fn literal_xml(text: &str) -> Option<String> {
    text.chars().all(is_xml_char).then(|| format!("<citazione>{}</citazione>", esc(text)))
}

fn main() {
    assert!(literal_xml("parola\0fine").is_none());
    print!("{}", literal_xml("È <qui> & là.\r\nRiga 2.").unwrap());
}
