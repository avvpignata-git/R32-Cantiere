use opencode_search::{SlabFind,fulltext::{rank,Hit,Kind}};
use office_protocol::{write_frame,read_frame};
use rune_parts::{BudgetProfile,check_outline};
use std::time::Instant;

fn main(){
 let docs=["Corpo Word: quindici giorni","Nota: quindici giorni","PDF 1: quindici giorni","PDF 2: quindici giorni"];
 let mut index=SlabFind::default();
 let mut hits=vec![];
 for (n,s) in docs.iter().enumerate(){
    index.push(s);
    hits.push(Hit{session:"pratica".into(),entity:Some(n.to_string()),kind:Kind::Tool,
    title:String::new(),body:s.to_string(),updated_ms:1,active_project:true});
 }
 let q="quindici giorni";
 let mut locators=vec![];
 index.find(q,|m|{assert_eq!(&docs[m.row][m.bytes],q);locators.push(m.row)});
 assert_eq!(locators,[0,1,2,3]);
 let subset=rank(&hits,q,1,2);
 assert_eq!((subset.len(),subset[1].more),(2,2));
 assert_eq!(rank(&hits,q,1,hits.len()).len(),4);
 println!("provenienze 4, rank(2) 2+2, rank completo 4");
 let mut src=SlabFind::default();
 src.push("È in città, non è dovuto.");
 let mut spans=vec![];
 src.find("citta",|m|spans.push(m.bytes));
 assert_eq!(spans.len(),1);
 assert_eq!(&"È in città, non è dovuto."[spans[0].clone()],"città");
 let mut count=0;
 src.find("non è dovuto",|_|count+=1);
 assert_eq!(count,1);
 let rejection="La parte non ha mai, in alcuna sede, ricevuto la nota.";
 let preview=opencode_search::fulltext::snippet(rejection,"ricevuto",20).unwrap();
 assert!(preview.cut_before && !preview.text.contains("non"));
 println!("estratto {:?}",preview.text);
 let mut boundary=SlabFind::default();
 boundary.push("quindici");boundary.push("giorni");
 boundary.find("quindici\ngiorni",|_|panic!("tra fonti"));
 let mut wire=vec![];
 write_frame(&mut wire,&"nota",b"doc").unwrap();
 let (msg,payload)=read_frame::<_,String>(&mut &wire[..]).unwrap().unwrap();
 assert_eq!(msg,"nota");assert_eq!(payload,b"doc");
 assert!(read_frame::<_,String>(&mut &wire[..wire.len()-1]).is_err());
 assert!(office_protocol::Kind::of("atto.DOCX").is_some());
 assert!(office_protocol::Kind::of("atto.pdf").is_none());
 assert!(!check_outline("sconosciuto prova",&BudgetProfile::CARD).is_empty());
 assert!(check_outline("row\n  box Oggi\n    item Nota\n  arrow\n  box Domani\n    item Replica",&BudgetProfile::CARD).is_empty());
 println!("UTF8, negazione, protocollo, tipi e schede OK");
 let rows:Vec<_>=(0..10000).map(|i|format!("Allegato {i}: la nota è stata ricevuta {}.",if i%100==0{q}else{"ieri"})).collect();
 let mut slab=SlabFind::default();
 let start=Instant::now();
 for r in &rows{slab.push(r)}
 println!("build_us {} estimated_bytes {}",start.elapsed().as_micros(),slab.estimated_bytes());
 for q in ["quindici giorni","è stata","stata","è stata ricevuta quindici giorni"] {
 let mut times=[vec![],vec![]];
 for i in 0..110{
   for j in [i%2,1-i%2]{
     let start=Instant::now();
     let mut got=vec![];
     let needle=std::hint::black_box(q);
     if j==0 {slab.find(needle,|m|got.push((m.row,m.bytes.start)));}
     else {for (k,r) in rows.iter().enumerate(){for (p,_) in r.match_indices(needle){got.push((k,p))}}}
     let elapsed=start.elapsed().as_nanos();
     let step=if q=="è stata" || q=="stata"{1}else{100};assert_eq!(got.len(),10000/step);
     for (idx,(row,pos)) in got.iter().enumerate(){assert_eq!(*row,idx*step);assert!(rows[*row][*pos..].starts_with(q))}
     if i>=10{times[j].push(elapsed)}
   }
 }
 for mut v in times{v.sort();println!("{q} p50_ns {} p95_ns {}",v[49],v[94]);}
}
}

#[test]
fn differential() { main(); }

#[test]
fn normalized_is_not_verbatim() {
    let line="È giunto. E giunto.";
    let mut slab=SlabFind::default();
    slab.push(line);
    let mut found=Vec::new();
    slab.find("e giunto",|m|found.push(&line[m.bytes]));
    assert_eq!(found,["È giunto","E giunto"]);
    assert_eq!(found.into_iter().filter(|x|*x=="E giunto").count(),1);
}

#[test]
fn duplicate_origins_and_stale_reference() {
    let origins=[("P","docx","body",1),("P","docx","footnote",1),("P","pdf","p1",1),("P","pdf","p2",1),("Q","pdf","p2",1)];
    let mut slab=SlabFind::default();
    for _ in origins {slab.push("quindici giorni")}
    let resolve=|case:&str,rev:u64| {
        let mut out=Vec::new();
        slab.find("quindici giorni",|m|{
            let (c,f,p,r)=origins[m.row];
            if c==case && r==rev {out.push((f,p,m.bytes))}
        });
        out
    };
    assert_eq!(resolve("P",1).len(),4);
    assert_eq!(resolve("Q",1).len(),1);
    assert!(resolve("P",2).is_empty());
}
