mod pst_inventory_probe;
use std::io::{Cursor, Read};

#[test]
fn recovers_incapsulated_text_from_a_synthetic_archive() {
    let cms = std::fs::read("fixture.cms").unwrap();
    let expected = std::fs::read("payload.txt").unwrap();
    let archive = pst_inventory_probe::archive(&cms);
    let mut pst = craft_pst::Pst::open(Cursor::new(archive.as_slice())).unwrap();
    let msg = pst_inventory_probe::metadata(&mut pst);
    let mut recovered = Vec::new();
    pst.attachment_reader(&msg.attachments[0].id).unwrap().read_to_end(&mut recovered).unwrap();
    assert_eq!(recovered, cms);
    assert_eq!(craft_ber::signed_content(&recovered).unwrap(), expected);
}
