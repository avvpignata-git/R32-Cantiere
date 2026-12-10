mod prepared_source;
mod source_slice;

use prepared_source::PreparedText;
use source_slice::checked_passage;
use std::hint::black_box;
use std::time::Instant;

type Range = (usize, usize);

#[inline(never)]
fn full_validation_each(data: &[u8], ranges: &[Range]) -> usize {
    ranges.iter().map(|&(s, e)| {
        let (s, e) = black_box((s, e));
        black_box(checked_passage(black_box(data), s, e)).map_or(0, str::len)
    }).sum()
}

#[inline(never)]
fn full_validation_once(data: &[u8], ranges: &[Range]) -> usize {
    let source = match black_box(PreparedText::new(black_box(data))) {
        Some(text) => text,
        None => return 0,
    };
    ranges.iter().map(|&(s, e)| {
        let (s, e) = black_box((s, e));
        black_box(source.passage(s, e)).map_or(0, str::len)
    }).sum()
}

fn measure(f: fn(&[u8], &[Range]) -> usize, data: &[u8], ranges: &[Range], iterations: usize) -> f64 {
    let start = Instant::now();
    for _ in 0..iterations {
        black_box(f(black_box(data), black_box(ranges)));
    }
    start.elapsed().as_nanos() as f64 / iterations as f64
}

fn main() {
    println!("bytes,quotes,pair,iterations,each_ns,once_ns");
    // A block exactly 64 bytes long with UTF-8 both near the range and
    // elsewhere. Every measured range begins and ends on a byte boundary.
    let mut block = "È nota con 🎯, testo e fonti\n".as_bytes().to_vec();
    let end = block.len();
    block.resize(64, b'x');
    for (size, iterations) in [(1024, 6000), (8192, 2000), (65536, 256)] {
        let data = block.repeat(size / block.len());
        let total_blocks = size / block.len();
        for n in [1, 4, 16, 32] {
            let ranges: Vec<_> = (0..n).map(|i| {
                let offset = ((i * 13 + 3) % total_blocks) * block.len();
                (offset, offset + end)
            }).collect();
            assert_eq!(full_validation_each(&data, &ranges), n * end);
            assert_eq!(full_validation_once(&data, &ranges), n * end);
            black_box(measure(full_validation_each, &data, &ranges, 128));
            black_box(measure(full_validation_once, &data, &ranges, 128));
            for pair in 0..20 {
                let (each, once) = if pair % 2 == 0 {
                    let each = measure(full_validation_each, &data, &ranges, iterations);
                    let once = measure(full_validation_once, &data, &ranges, iterations);
                    (each, once)
                } else {
                    let once = measure(full_validation_once, &data, &ranges, iterations);
                    let each = measure(full_validation_each, &data, &ranges, iterations);
                    (each, once)
                };
                println!("{size},{n},{pair},{iterations},{each:.3},{once:.3}");
            }
        }
    }
}
