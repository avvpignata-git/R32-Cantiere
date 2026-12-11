// Fixed synthetic case for the next composition. Not a general JSON codec.
#[path = "context_projection.rs"]
mod context_projection;
use context_projection::{Extra, LAYERS, Layer, project_context};

pub fn fixture_capsule() -> String {
    let labels = ["Regola studio", "Specialista", "Materia", "Progetto A", "Quesito",
                  "Fonte locale", "Controlla «È qui»"];
    let layers = std::array::from_fn(|i| Layer {
        kind:LAYERS[i], scope:if i<3 { "studio" } else { "demo-a" },
        revision:"v2", text:labels[i],
    });
    let candidate = Extra {id:"allowed", project:"demo-a", approved:true,
        priority:0, abstract_text:"Nota di prova"};
    let foreign = Extra {id:"not-allowed", project:"demo-b", approved:true,
        priority:0, abstract_text:"NON INOLTRARE"};
    let p = project_context("demo-a", &layers, &[candidate,foreign], 2048, |project, rows, extras| {
        // This restricted fixture codec accepts no escaping-sensitive field.
        let context = rows.iter().map(|r| r.text).chain(extras.iter().map(|e| e.abstract_text))
            .collect::<Vec<_>>().join(" | ");
        if context.chars().any(|c| c.is_control() || matches!(c, '\\' | '"')) { return None }
        Some(format!(r#"{{"project":"{project}","revision":"v2","procedure":"P2","context":"{context}","nextStep":"Confronta la nota"}}"#).into_bytes())
    }).unwrap();
    assert_eq!(p.not_eligible_count, 1);
    let printed = String::from_utf8(p.wire.unwrap()).unwrap();
    assert!(printed.contains("Nota di prova") && !printed.contains("NON INOLTRARE"));
    printed
}

#[cfg(not(test))]
fn main() {
    println!("{}", fixture_capsule());
}
