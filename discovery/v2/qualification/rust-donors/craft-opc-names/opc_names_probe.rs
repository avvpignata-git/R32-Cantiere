// Laboratory only: name arithmetic within fixed synthetic Word package parts.
#[path = "opc_names.rs"]
mod opc;
use opc::{dir_of, file_of, relative, rels_path, resolve};

#[test]
fn locates_related_internal_word_resources_without_opening_them() {
    let source = "word/document.xml";
    assert_eq!(rels_path(source), "word/_rels/document.xml.rels");
    for target in ["word/styles.xml", "word/numbering.xml", "word/footnotes.xml"] {
        let local = relative(source, target);
        assert_eq!(local, file_of(target));
        assert_eq!(resolve(dir_of(source), &local), target);
    }
}
