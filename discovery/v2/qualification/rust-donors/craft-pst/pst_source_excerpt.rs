mod pst_inventory_probe;
mod read_embedded;
#[path = "../../harness-matching/source_slice.rs"]
mod source_slice;

#[test]
fn signed_attachment_text_can_supply_one_verbatim_excerpt_not_its_surroundings() {
    let cms = std::fs::read("fixture.cms").unwrap();
    let archive = pst_inventory_probe::archive(&cms);
    let mut pst = craft_pst::Pst::open(std::io::Cursor::new(archive.as_slice())).unwrap();
    let item = pst_inventory_probe::find_ref(&mut pst);
    let payload = read_embedded::extract(&mut pst, &item, 0, 65_536).unwrap();
    // Boundaries are locally chosen for the fixture; the bytes are extracted, not inferred.
    assert_eq!(source_slice::checked_passage(&payload, 10, 28), Some("contenuto fittizio"));
    assert_ne!(source_slice::checked_passage(&payload, 10, 28), Some("contenuto approvato"));
}
