use std::{env,fs, hint::black_box, time::Instant};

#[test]
fn roundtrip() {
    let dir = env::var("FIXTURES").unwrap();
    let out = env::var("OUTPUT").unwrap();
    let names = ["body", "textbox", "parallel", "cross_unmarked", "cross_named"];
    let mut fixtures = Vec::new();
    for name in names {
        let input = fs::read(format!("{dir}/{name}.docx")).unwrap();
        let doc = craft_docx::read(&input).unwrap();
        let once = craft_docx::write(&doc).unwrap();
        let restored = craft_docx::read(&once).unwrap();
        let twice = craft_docx::write(&restored).unwrap();
        fs::write(format!("{out}/{name}-1.docx"), once).unwrap();
        fs::write(format!("{out}/{name}-2.docx"), twice).unwrap();
        fixtures.push(input);
    }
    let iterations=100;
    let batches = env::var("T16_BATCHES").ok().and_then(|v| v.parse::<usize>().ok()).unwrap_or(5);
    assert!((1..=10).contains(&batches));
    for _ in 0..batches {
        let start=Instant::now();
        for _ in 0..iterations {
            for input in &fixtures {
                let read = craft_docx::read(black_box(input)).unwrap();
                let written = craft_docx::write(&read).unwrap();
                black_box(craft_docx::read(&written).unwrap());
            }
        }
        println!("roundtrip_n={} wall_ns={}",iterations*fixtures.len(),start.elapsed().as_nanos());
    }
}
