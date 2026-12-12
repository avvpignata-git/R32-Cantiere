// R33 offline probe: fixed, provider-neutral output shape. No parser or runtime adapter.
mod context_projection;
mod transport_budget;
use context_projection::{Extra,LAYERS,Layer,Projection,Stop,project_context};

fn quoted(out:&mut String, text:&str) {
    const HEX:&[u8;16]=b"0123456789abcdef";
    out.push('"');
    for c in text.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\u{0000}'..='\u{001f}' => {
                let b=c as usize;
                out.push_str("\\u00");
                out.push(HEX[b>>4] as char);
                out.push(HEX[b&15] as char);
            }
            c => out.push(c),
        }
    }
    out.push('"');
}

fn packet(project:&str,layers:&[Layer<'_>;7],extras:&[Extra<'_>])->Vec<u8> {
    let mut out=String::from(r#"{"schema":"r33-lab-1","project":"#);
    quoted(&mut out,project);
    out.push_str(r#","layers":["#);
    for (i,l) in layers.iter().enumerate() {
        if i!=0 {out.push(',');}
        out.push_str(r#"{"kind":"#); quoted(&mut out,l.kind);
        out.push_str(r#","scope":"#); quoted(&mut out,l.scope);
        out.push_str(r#","revision":"#); quoted(&mut out,l.revision);
        out.push_str(r#","text":"#); quoted(&mut out,l.text);
        out.push('}');
    }
    out.push_str(r#"],"sources":["#);
    for (i,s) in extras.iter().enumerate() {
        if i!=0 {out.push(',');}
        out.push_str(r#"{"id":"#); quoted(&mut out,s.id);
        out.push_str(r#","text":"#); quoted(&mut out,s.abstract_text);
        out.push('}');
    }
    out.push_str("]}");
    out.into_bytes()
}

fn projected<'a>(project:&str,layers:&[Layer<'_>;7],sources:&[Extra<'a>],budget:usize)
    ->Result<Projection<'a>,Stop> {
    project_context(project,layers,sources,budget,|p,l,x|Some(packet(p,l,x)))
}

const LABELS:[&str;7]=["Regola: «È» e e\u{301}", "Test \"sì\" | no", "Riga 1\r\nRiga 2\tFine",
    "Cartella\\fonte", "Il termine è di quindici giorni", "𐐷 | 😀 \u{2028}\u{2029}",
    r#""}],"project":"ALTRO","layers":[{"text":"LITERALE"#];
fn rules()->[Layer<'static>;7] {
    std::array::from_fn(|i|Layer{kind:LAYERS[i],scope:if i<3{"studio"}else{"demo-a"},revision:"v2",text:LABELS[i]})
}
fn candidates()->[Extra<'static>;3] {
    let chosen=Extra{id:"local",project:"demo-a",approved:true,priority:0,abstract_text:"Estratto\\\"\n\tÈ"};
    [chosen,Extra{id:"foreign",project:"demo-b",abstract_text:"FOREIGN MARKER",..chosen},
        Extra{id:"draft",approved:false,abstract_text:"DRAFT MARKER",..chosen}]
}
fn control_bytes()->String{(0u8..32).map(char::from).collect()}


// Fixed synthetic C1 data, cross-checked byte-for-byte as decoded values
// against the independently stored fixture by the Node qualification.
#[cfg(not(test))]
fn emit_counter() {
    const PROJECT:&str="fictional-c";
    const REVISION:&str="r2";
    const A:&str="Il registro interno indica che la consegna è stata registrata l'11 marzo.";
    const B:&str="Il registro del destinatario non riporta alcuna consegna l'11 marzo.";
    let rows=[("local-register",PROJECT,REVISION,A),
              ("receiving-register",PROJECT,REVISION,B),
              ("other-register","other-case",REVISION,B)];
    let mut scoped=String::from(r#"{"caseId":"C1","project":"fictional-c","revision":"r2","sources":["#);
    for (i,(id,scope,revision,text)) in rows.into_iter()
        .filter(|(_,scope,revision,_)|*scope==PROJECT&&*revision==REVISION).enumerate() {
        if i!=0 {scoped.push(',');}
        scoped.push_str(r#"{"id":"#);quoted(&mut scoped,id);
        scoped.push_str(r#","scope":"#);quoted(&mut scoped,scope);
        scoped.push_str(r#","revision":"#);quoted(&mut scoped,revision);
        scoped.push_str(r#","text":"#);quoted(&mut scoped,text);
        scoped.push('}');
    }
    scoped.push_str("]}");
    let labels=["Usa solo i dati forniti.","Confronta registri.","Non decidere il merito.",
        "Pratica inventata.","Che cosa risulta sulla data?",scoped.as_str(),
        "Rendi citazioni e conflitto nel formato concordato."];
    let layers=std::array::from_fn(|i|Layer{kind:LAYERS[i],
        scope:if i<3{"studio"}else{PROJECT}, revision:REVISION,text:labels[i]});
    let extras=[Extra{id:"memo",project:PROJECT,approved:true,priority:0,abstract_text:"Nota accessoria."},
        Extra{id:"foreign-extra",project:"other-case",approved:true,priority:0,abstract_text:"Materiale estraneo."}];
    let full=projected(PROJECT,&layers,&extras,4096).unwrap();
    let boundary=full.mandatory_bytes;
    for (label,budget) in [("full",4096),("boundary",boundary),("short",boundary-1)] {
        let p=projected(PROJECT,&layers,&extras,budget).unwrap();
        let omitted=p.omitted_for_budget.join(",");
        let wire=p.wire.map(|b|String::from_utf8(b).unwrap()).unwrap_or("null".into());
        println!(r#"{{"mode":"{label}","budget":{budget},"mandatory":{},"notEligible":{},"omitted":"{omitted}","packet":{wire}}}"#,
            p.mandatory_bytes,p.not_eligible_count);
    }
}

#[cfg(not(test))]
fn main() {
    if std::env::args().nth(1).as_deref()==Some("counter-lab") {emit_counter();return}
    if std::env::args().nth(1).as_deref()==Some("budget-lab") {
        transport_budget::emit(); return
    }
    let p=projected("demo-a",&rules(),&candidates(),8192).unwrap();
    println!("{}",String::from_utf8(p.wire.unwrap()).unwrap());
    let mut c=String::new();
    quoted(&mut c,&control_bytes());
    println!("{c}");
}

#[test]
fn string_escapes_all_c0_without_touching_other_unicode() {
    let mut s=String::new();
    quoted(&mut s,&control_bytes());
    assert_eq!(s.matches("\\u00").count(),32);
    assert_eq!(s.len(),2+6*32);
    let mut s=String::new();quoted(&mut s,"é e\u{301} 𐐷");
    assert_eq!(s,"\"é e\u{301} 𐐷\"");
}
#[test]
fn exact_serialized_budget_not_raw_text_length() {
    let layers=rules();
    let extras=candidates();
    let full=projected("demo-a",&layers,&extras,8192).unwrap();
    let bytes=full.wire.unwrap();
    let mandatory=full.mandatory_bytes;
    assert!(mandatory>layers.iter().map(|l|l.text.len()).sum::<usize>());
    let reject=projected("demo-a",&layers,&extras,mandatory-1).unwrap();
    assert!(reject.wire.is_none());
    let base=projected("demo-a",&layers,&extras,mandatory).unwrap();
    assert_eq!(base.wire.unwrap().len(),mandatory);
    assert_eq!(base.omitted_for_budget,["local"]);
    assert_eq!(projected("demo-a",&layers,&extras,bytes.len()).unwrap().wire,Some(bytes));
}
#[test]
fn foreign_draft_and_wrong_scope_stay_out() {
    let layers=rules();
    let extras=candidates();
    let p=projected("demo-a",&layers,&extras,8192).unwrap();
    assert_eq!(p.not_eligible_count,2);
    let wire=String::from_utf8(p.wire.unwrap()).unwrap();
    assert!(!wire.contains("FOREIGN MARKER")&&!wire.contains("DRAFT MARKER"));
    assert_eq!(projected("demo-b",&layers,&extras,8192),Err(Stop::InvalidInput));
}
