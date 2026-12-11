mod pst_inventory_probe;
mod read_embedded;
use std::io::Cursor;
use read_embedded::{extract, Stop};

fn inspect(attachment: Option<&[u8]>, index: usize, limit: u64) -> Result<Vec<u8>, Stop> {
    let archive = pst_inventory_probe::archive_optional(attachment);
    let mut pst = craft_pst::Pst::open(Cursor::new(archive.as_slice())).unwrap();
    let object = pst_inventory_probe::find_ref(&mut pst);
    extract(&mut pst, &object, index, limit)
}

#[test]
fn recovers_encapsulated_text_from_a_synthetic_archive() {
    let cms = std::fs::read("fixture.cms").unwrap();
    let expected = std::fs::read("payload.txt").unwrap();
    assert_eq!(inspect(Some(&cms), 0, cms.len() as u64).unwrap(), expected);
}

#[test]
fn missing_attachment_returns_no_payload() {
    assert_eq!(inspect(None, 0, 4096), Err(Stop::NoAttachment));
    assert_eq!(inspect(Some(b"synthetic"), 1, 4096), Err(Stop::NoAttachment));
}

#[test]
fn rejects_attachment_above_explicit_limit() {
    let cms = std::fs::read("fixture.cms").unwrap();
    assert_eq!(inspect(Some(&cms), 0, cms.len() as u64 - 1), Err(Stop::TooLarge));
}

#[test]
fn detached_or_ordinary_attachment_is_not_embedded_text() {
    let detached = std::fs::read("detached.cms").unwrap();
    assert_eq!(inspect(Some(&detached), 0, 65536), Err(Stop::NoEmbeddedContent));
    assert_eq!(inspect(Some(b"plain file"), 0, 65536), Err(Stop::NoEmbeddedContent));
}
