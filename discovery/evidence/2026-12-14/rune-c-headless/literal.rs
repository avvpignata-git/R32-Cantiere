use opencode_search::SlabFind;
use std::ops::Range;

fn hits(rows: &[&str], query: &str) -> Vec<(usize,Range<usize>,String)> {
    let mut slab=SlabFind::default();
    for row in rows {slab.push(row)}
    let mut found=Vec::new();
    slab.find(query,|hit|{
        let literal=rows[hit.row].get(hit.bytes.clone()).expect("UTF-8 boundaries");
        found.push((hit.row,hit.bytes,literal.to_owned()));
    });
    found
}

#[test]
fn normalization_retrieves_three_but_proves_only_literal_bytes() {
    // Composed, decomposed and ASCII; prefix shifts offsets by multibyte bytes.
    let rows=["§ città", "§ citta\u{0300}", "§ citta"];
    let result=hits(&rows,"citta");
    assert_eq!(result,[(0,3..9,"città".into()),(1,3..10,"citta\u{0300}".into()),(2,3..8,"citta".into())]);
    assert_eq!(result.iter().filter(|(_,_,s)|s=="città").count(),1);
    let accented=hits(&rows,"città");
    assert_eq!(accented.iter().map(|(row,_,_)|*row).collect::<Vec<_>>(),[0,1]);
}

#[test]
fn matching_slice_can_survive_a_change_of_meaning() {
    // Even equal byte length and quote position do not identify the original.
    let originals=["La nota non risulta ricevuta.", "La nota già risulta ricevuta."];
    let refs=hits(&originals,"ricevuta");
    // Match spans are evidence about the search, not evidence of delivery.
    assert_eq!(refs.len(),2);
    assert_eq!(refs[0].2,refs[1].2);
    assert_ne!(originals[0],originals[1]);
    let same_position=["Atto: non risulta.", "Atto: qui risulta."];
    let refs=hits(&same_position,"risulta");
    assert_eq!(refs[0].1,refs[1].1);
    assert_eq!(refs[0].2,refs[1].2);
    assert_ne!(same_position[0].as_bytes(),same_position[1].as_bytes());
}
