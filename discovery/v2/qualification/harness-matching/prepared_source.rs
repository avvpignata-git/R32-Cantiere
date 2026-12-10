//! Initial experiment: validate UTF-8 once for one borrowed immutable snapshot.
//! Does not cache provenance, digest, document identity or access permission.
pub(crate) struct PreparedText<'a>(&'a str);

impl<'a> PreparedText<'a> {
    pub(crate) fn new(snapshot: &'a [u8]) -> Option<Self> {
        if snapshot.len() > 65536 {
            return None;
        }
        std::str::from_utf8(snapshot).ok().map(Self)
    }

    pub(crate) fn passage(&self, start: usize, end: usize) -> Option<&'a str> {
        if start >= end || end - start > 4096 {
            return None;
        }
        self.0.get(start..end)
    }
}

#[test]
fn multiple_ranges_do_not_require_preparing_twice() {
    let source = PreparedText::new("nota\nÈ B\nfine".as_bytes()).unwrap();
    assert_eq!(source.passage(0, 4), Some("nota"));
    assert_eq!(source.passage(5, 9), Some("È B"));
    assert_eq!(source.passage(6, 9), None);
    assert!(PreparedText::new(b"valid quote\xff").is_none());
}
