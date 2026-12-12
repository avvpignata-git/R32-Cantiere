#[allow(dead_code,unused_imports)]
mod text;
use craft_pdf::{open_slice_with_options, OpenError, OpenOptions, interpret::InterpreterSettings};
use std::io::Read;
fn main() {
    let path=std::env::args_os().nth(1).expect("fixture");
    let mut bytes=Vec::new();
    std::fs::File::open(path).unwrap().take(16_385).read_to_end(&mut bytes).unwrap();
    let options=OpenOptions{max_input_bytes:16_384,..OpenOptions::default()};
    assert!(matches!(open_slice_with_options(&bytes,None,&OpenOptions{max_input_bytes:16,..OpenOptions::default()}),Err(OpenError::InputLimit{limit:16})));
    let pdf=open_slice_with_options(&bytes,None,&options).unwrap();
    let opts=InterpreterSettings::default();
    let phrase="quindici giorni";
    assert_eq!(pdf.pages().len(),2);
    for page in 0..2 {
        let page_text=text::extract_page(&pdf,page,&opts).unwrap();
        assert!(!page_text.truncated);
        let s=page_text.plain_text();
        let marker=["pagina prima","pagina seconda"][page];
        let other=["pagina seconda","pagina prima"][page];
        assert!(s.lines().any(|l|l==marker));
        assert!(s.lines().all(|l|l!=other));
        let ranges=page_text.find_opts(phrase,true,true);
        let [range]=ranges.as_slice() else {panic!("expected unique phrase on the selected page")};
        assert_eq!(page_text.text_of(range.clone()),phrase);
        assert!(page_text.glyphs[range.clone()].iter().all(|g|g.rect.iter().all(|v|v.is_finite())));
        for row in s.lines() {println!("TEXT\t{}\t{}",page+1,row);}
        println!("SPAN\t{}\t{}..{}\t{}",page+1,range.start,range.end,phrase);
    }
    assert!(text::extract_page(&pdf,2,&opts).is_none());
    println!("GATES\tinput cap; page absent; no truncation reported; page-specific marker");
}
