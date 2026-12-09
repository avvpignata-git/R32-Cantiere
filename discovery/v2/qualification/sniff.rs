use craft_sniff::{HEAD,Kind,identify};
use std::hint::black_box;
use std::time::Instant;

#[test]
fn compare_magic_signature_oracle_and_false_positive() {
    fn oracle(b:&[u8])->Option<Kind>{
        if b.starts_with(b"%PDF-"){Some(Kind::Pdf)}
        else if b.starts_with(b"\x89PNG\r\n\x1a\n"){Some(Kind::Png)}
        else {None}
    }
    let fixtures: &[&[u8]]=&[b"%PDF-1.7\ntruncated",b"\x89PNG\r\n\x1a\n",b"%PD",b"plain text",b""];
    for b in fixtures {assert_eq!(identify(b),oracle(b));}
    assert_eq!(HEAD,4096);
    // Format hints deliberately classify a truncated file as PDF.
    assert_eq!(identify(b"%PDF-"),Some(Kind::Pdf));
    let calls=500_000;
    for _ in 0..3 {
        let start=Instant::now();
        for n in 0..calls {black_box(identify(black_box(fixtures[n%fixtures.len()])));}
        let observed=start.elapsed().as_nanos();
        let start=Instant::now();
        for n in 0..calls {black_box(oracle(black_box(fixtures[n%fixtures.len()])));}
        println!("sniff_n={calls} craft_wall_ns={observed} simple_oracle_wall_ns={}",start.elapsed().as_nanos());
    }
}
