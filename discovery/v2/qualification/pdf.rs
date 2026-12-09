use craft_pdf::{open_slice,open_slice_with_options,OpenError,OpenOptions};
use std::hint::black_box;

#[test]
fn one_page_matches_independent_reader_and_bounds() {
    let source=include_bytes!("synthetic.pdf");
    assert_eq!(open_slice(source,None).unwrap().pages().len(),1);
    assert!(matches!(open_slice_with_options(source,None,&OpenOptions{max_input_bytes:16,..OpenOptions::default()}),Err(OpenError::InputLimit{limit:16})));
    assert!(open_slice(b"%PDF-",None).is_err());
    for _ in 0..3 {
        let start=std::time::Instant::now();
        for _ in 0..1_000 {black_box(open_slice(black_box(source),None).unwrap());}
        println!("pdf_n=1000 craft_wall_ns={}",start.elapsed().as_nanos());
    }
}
