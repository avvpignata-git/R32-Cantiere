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
