use craft_wordmodel::StoryRef;
use std::hint::black_box;

#[test]
fn tracked_changes_final_text_and_docx_roundtrip() {
    let source=include_bytes!("synthetic.docx");
    let doc=craft_docx::read(source).expect("read baseline OOXML");
    let final_text=doc.final_text(StoryRef::Body);
    assert_eq!(final_text.lines().collect::<Vec<_>>(),["Titolo sintetico","Nuovo"]);
    assert!(doc.plain_text(StoryRef::Body).contains("Precedente"));
    let written=craft_docx::write(&doc).expect("write fixture");
    let restored=craft_docx::read(&written).expect("re-read fixture");
    assert_eq!(restored.final_text(StoryRef::Body),final_text);
    assert!(restored.plain_text(StoryRef::Body).contains("Precedente"));
    assert!(craft_docx::read(b"not a zip").is_err());
    for _ in 0..3 {
        let start=std::time::Instant::now();
        for _ in 0..1_000 {black_box(craft_docx::read(black_box(source)).unwrap());}
        println!("docx_n=1000 craft_wall_ns={}",start.elapsed().as_nanos());
    }
}
