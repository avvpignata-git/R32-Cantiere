fn run(left: &[&str], right: &[(&str, &str)]) -> Vec<Option<usize>> {
    let mut matched = vec![None; left.len()];
    let mut used = BTreeSet::new();
    claim_pass(left.iter().map(|x| Some(*x)),
               right.iter().map(|x| Some(x.1)),
               &mut matched, &mut used, ());
    matched.into_iter().map(|m| m.map(|v| v.0)).collect()
}

fn main() {
    let a = [("a", "same"), ("b", "same")];
    let b = [a[1], a[0]];
    let unique = [("sole", "same")];
    fn matches(right: &[(&'static str, &str)]) -> Option<&'static str> {
        run(&["same"], right)[0].map(|i| right[i].0)
    }
    // Keep the output bounded and the known values fixed; no arbitrary content is emitted.
    assert_eq!(matches(&unique), Some("sole"));
    assert_eq!(matches(&a), Some("a"));
    assert_eq!(matches(&b), Some("b"));
    assert_eq!(run(&["different"], &unique), vec![None]);
    assert_eq!(run(&["same", "same"], &unique), vec![Some(0), None]);
    println!(r#"{{"unique":"sole","ambiguous_ab":"a","ambiguous_ba":"b","no_equal_key":null,"one_right_row_used_once":true}}"#);
}
