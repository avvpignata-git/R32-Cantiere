use craft_sniff::{identify, Kind};
#[test]
fn tiny_pdf_label_alone_is_not_validation() {
    assert_eq!(identify(b"%PDF-"), Some(Kind::Pdf));
}
