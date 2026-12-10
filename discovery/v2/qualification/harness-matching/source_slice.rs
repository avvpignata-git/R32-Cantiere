//! Initial UTF-8 byte-range primitive for a locally verified source snapshot.
//! This function does not verify identity, version, digest, or permissions.
const MAX_SNAPSHOT: usize = 65536;
const MAX_PASSAGE: usize = 4096;

pub fn checked_passage(data: &[u8], start: usize, end: usize) -> Option<&str> {
    if data.len() > MAX_SNAPSHOT || start >= end || end - start > MAX_PASSAGE {
        return None;
    }
    std::str::from_utf8(data).ok()?.get(start..end)
}

#[test]
fn same_synthetic_excerpt_as_python_and_no_half_character() {
    let source = "inizio riservato\nÈ la fonte.\nfine riservata\n".as_bytes();
    assert_eq!(checked_passage(source, 17, 29), Some("È la fonte."));
    assert_eq!(checked_passage(source, 18, 29), None);
}
