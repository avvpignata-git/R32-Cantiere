// R33 targeted probe; names.rs and names_tests.rs are extracted from a pinned donor.
mod names;
#[cfg(test)]
mod names_tests;

#[test]
fn export_name_is_a_suggestion_and_fixed_fallback_also_needs_validation() {
    let candidate = names::safe_file_name("  Relazione: consegna?.docx ", "allegato");
    assert_eq!(candidate, "Relazione_ consegna_.docx");
    assert!(names::is_plain_file_name(&candidate));
    let trusted_fallback = names::safe_file_name("...", "allegato");
    assert_eq!(trusted_fallback, "allegato");
    assert!(names::is_plain_file_name(&trusted_fallback));
    assert!(!names::is_plain_file_name(&names::safe_file_name("...", "archivio/allegato")));
}

#[test]
fn numbering_needs_to_check_taken_names_under_the_target_comparison() {
    use names::{CopyNumbering, unique_file_name};
    let used = ["RELAZIONE.docx", "Relazione (2).docx"];
    let result = unique_file_name("Relazione.docx", CopyNumbering::Parenthesized,
        |suggestion| used.iter().any(|name| name.eq_ignore_ascii_case(suggestion)));
    assert_eq!(result, "Relazione (3).docx");
    let case_sensitive = unique_file_name("Relazione.docx", CopyNumbering::Parenthesized,
        |suggestion| used.contains(&suggestion));
    assert_eq!(case_sensitive, "Relazione.docx");
}

#[test]
fn equivalent_unicode_names_are_not_normalized_by_the_donor() {
    use names::{CopyNumbering, safe_file_name, unique_file_name};
    let composed = safe_file_name("caffè.pdf", "allegato");
    let decomposed = safe_file_name("caffe\u{300}.pdf", "allegato");
    assert_ne!(composed, decomposed);
    let result = unique_file_name(&decomposed, CopyNumbering::Space,
        |suggestion| suggestion.replace("e\u{300}", "è") == composed);
    assert_eq!(result, "caffe\u{300} 2.pdf");
}

#[test]
fn extension_is_preserved_but_numbering_can_exceed_name_budget() {
    use names::{CopyNumbering, MAX_NAME_BYTES, safe_file_name, unique_file_name};
    let candidate = safe_file_name(&format!("{}.docx", "è".repeat(150)), "allegato");
    assert!(candidate.len() <= MAX_NAME_BYTES && candidate.ends_with(".docx"));
    let numbered = unique_file_name(&candidate, CopyNumbering::Parenthesized,
        |suggestion| suggestion == candidate);
    assert!(numbered.ends_with(" (2).docx"));
    assert!(numbered.len() > MAX_NAME_BYTES);
}

#[test]
fn exhaustion_does_not_guarantee_the_returned_name_is_free() {
    use names::{CopyNumbering, unique_file_name};
    use std::cell::Cell;
    let attempts = Cell::new(0);
    let last = unique_file_name("relazione.pdf", CopyNumbering::Space, |_| {
        attempts.set(attempts.get() + 1);
        true
    });
    assert_eq!(attempts.get(), 10_001);
    assert_eq!(last, "relazione 10001.pdf");
}
