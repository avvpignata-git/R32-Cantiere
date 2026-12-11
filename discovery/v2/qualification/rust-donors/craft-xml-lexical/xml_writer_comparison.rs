// Initial differential check for the prospective timing trial. This reference
// covers only fixed valid text; common XML character checks are timed separately.
include!("xml_lexical.rs");

fn baseline_text(input: &str) -> String {
    let mut out = String::with_capacity(input.len());
    for c in input.chars() {
        let entity = match c {
            '&' => "&amp;",
            '<' => "&lt;",
            '>' => "&gt;",
            '\r' => "&#13;",
            _ => { out.push(c); continue; }
        };
        out.push_str(entity);
    }
    out
}

#[test]
fn same_output_with_plain_ascii_italian_and_markup() {
    for s in ["Un atto semplice.\n", "È un’altra ragione: € 10.", "<atto> & &amp;\r\nRiga 2"] {
        assert!(s.chars().all(is_xml_char));
        assert_eq!(esc(s), baseline_text(s));
    }
}

const INPUT_CAP: usize = 4096;
fn guarded(input: &str, writer: fn(&str) -> String) -> Option<String> {
    (input.len() <= INPUT_CAP && input.chars().all(is_xml_char)).then(|| writer(input))
}

#[test]
fn same_refusal_at_common_boundary() {
    for s in ["a\0b", &"é".repeat(2049)] {
        assert_eq!(guarded(s, esc), None);
        assert_eq!(guarded(s, baseline_text), None);
    }
    let at_cap = "é".repeat(2048);
    assert_eq!(guarded(&at_cap, esc), Some(at_cap.clone()));
    assert_eq!(guarded(&at_cap, baseline_text), Some(at_cap));
}

#[cfg(not(test))]
fn measure(input: &str, writer: fn(&str) -> String, cycles: u32) -> u128 {
    use std::{hint::black_box, time::Instant};
    let now = Instant::now();
    for _ in 0..cycles {
        drop(black_box(guarded(black_box(input), black_box(writer)).unwrap()));
    }
    now.elapsed().as_nanos()
}

#[cfg(not(test))]
fn main() {
    let inputs = [
        ("ascii", "Norma di prova. Il termine decorre alla data.\n"),
        ("italiano", "È un’altra ragione: più attività, già svolta. €\n"),
        ("markup", "<termine> & &amp; «dati»\r\nRiga 2.\n"),
    ];
    let cycles = 8000;
    println!("pattern,bytes,round,first,craft_ns,baseline_ns,cycles");
    for (name, unit) in inputs {
        for target in [128, INPUT_CAP] {
            let input = unit.repeat(target / unit.len());
            assert_eq!(guarded(&input, esc), guarded(&input, baseline_text));
            measure(&input, esc, 1000);
            measure(&input, baseline_text, 1000);
            for round in 0..12 {
                let (craft, base, first) = if round % 2 == 0 {
                    (measure(&input, esc, cycles), measure(&input, baseline_text, cycles), "craft")
                } else {
                    let b = measure(&input, baseline_text, cycles);
                    (measure(&input, esc, cycles), b, "baseline")
                };
                println!("{name},{},{round},{first},{craft},{base},{cycles}", input.len());
            }
        }
    }
}
