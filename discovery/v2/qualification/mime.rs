use craft_mime::{parse,Limits};
use std::hint::black_box;

#[test]
fn rfc_attachment_against_independent_oracle_and_caps() {
    let eml=include_bytes!("synthetic.eml");
    let limit=Limits {max_input:4096,max_decoded:1024,max_parts:8,max_depth:4,.. Limits::default()};
    let msg=parse(eml,&limit);
    assert!(!msg.truncated);
    let leaves=msg.root.leaves();
    assert_eq!(leaves.len(),2);
    assert_eq!(leaves[1].file_name().as_deref(),Some("payload.bin"));
    assert_eq!(leaves[1].data(), &[0u8,1,2,255]);
    assert!(parse(eml, &Limits {max_input:40,..limit}).truncated);
    for _ in 0..3 {
        let start=std::time::Instant::now();
        for _ in 0..20_000 {
            black_box(parse(black_box(eml),&limit));
        }
        println!("mime_n=20000 craft_wall_ns={}",start.elapsed().as_nanos());
    }
}
