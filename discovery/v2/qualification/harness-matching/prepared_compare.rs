mod prepared_source;
mod source_slice;

#[test]
fn same_results_as_one_pass_per_citation_at_document_and_range_limits() {
    for data in [
        Vec::new(), "aè🎯漢\n".repeat(12).into_bytes(), b"text\xff".to_vec(),
        vec![b'x'; 4095], vec![b'x'; 4096], vec![b'x'; 4097],
        vec![b'x'; 65535], vec![b'x'; 65536], vec![b'x'; 65537],
    ] {
        let prepared = prepared_source::PreparedText::new(&data);
        let size = data.len();
        let indices = [0, 1, 2, 3, 5, 6, 9, 10, 4095, 4096, 4097, size, size + 1, usize::MAX];
        for &start in &indices {
            for &end in &indices {
                assert_eq!(
                    prepared.as_ref().and_then(|p| p.passage(start, end)),
                    source_slice::checked_passage(&data, start, end),
                    "size={size}, start={start}, end={end}"
                );
            }
        }
    }
}
