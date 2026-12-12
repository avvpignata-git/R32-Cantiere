// Read-only synthetic DOCX source carried into the real R33 lab packet.
use super::{quoted,projected,rules,Layer};
use super::super::{Anchor,Origin,Scope,resolve,fixture,body_anchor,note_anchor,SCOPE};

fn compose(archive:&[u8], current:Scope<'_>, expected:Origin, anchor:&Anchor<'_>, budget:usize)
    ->Option<Vec<u8>> {
    let literal=resolve(archive,current,expected,anchor)?;
    let address=match expected {
        Origin::BodyBefore=>"body/0/before",
        Origin::BodyAfter=>"body/0/after",
        Origin::LinkedFootnote=>"body/0/linked-footnote/0",
    };
    let mut citation=String::from(r#"{"schema":"r33-word-citation-lab-1","document":"#);
    quoted(&mut citation,current.document);
    citation.push_str(r#","archive_sha256":"#); quoted(&mut citation,anchor.archive_sha256);
    citation.push_str(r#","origin":"#); quoted(&mut citation,address);
    citation.push_str(&format!(r#","start":{},"end":{},"literal":"#,anchor.bytes.start,anchor.bytes.end));
    quoted(&mut citation,&literal);
    citation.push('}');
    let l=rules().map(|old| Layer {
        scope:if old.scope=="studio"{old.scope}else{current.project},
        revision:if old.scope=="studio"{old.revision}else{current.revision},
        text:if old.kind=="evidence_refs"{citation.as_str()}else{old.text},
        ..old
    });
    projected(current.project,&l,&[],budget).ok()?.wire
}

#[test]
fn emits_body_and_explicit_note_as_distinct_verified_provenance() {
    let bytes=fixture();
    let result=compose(&bytes,SCOPE,Origin::BodyAfter,&body_anchor(),8192).unwrap();
    let note=compose(&bytes,SCOPE,Origin::LinkedFootnote,&note_anchor(),8192).unwrap();
    assert_ne!(result,note);
    for (name,packet) in [("body",result),("note",note)] {
        assert!(packet.len()<4096);
        println!("R33_WORD_PACKET {name} {}",String::from_utf8(packet).unwrap());
    }
    assert_eq!(fixture(),bytes);
}

#[test]
fn mandatory_word_reference_cannot_fallback_or_sneak_in_from_another_scope() {
    let bytes=fixture();
    let body=body_anchor();
    for target in [Origin::LinkedFootnote,Origin::BodyBefore] {
        assert!(compose(&bytes,SCOPE,target,&body,8192).is_none());
    }
    for scope in [Scope{project:"demo-b",..SCOPE},Scope{revision:"v2",..SCOPE},
                  Scope{document:"other-word",..SCOPE}] {
        assert!(compose(&bytes,scope,Origin::BodyAfter,&body,8192).is_none());
    }
    let wrong=Anchor{wording:"trenta giorni",..body};
    assert!(compose(&bytes,SCOPE,Origin::BodyAfter,&wrong,8192).is_none());
}

#[test]
fn changed_archive_and_tight_budget_emit_no_packet() {
    let mut bytes=fixture();
    let anchor=body_anchor();
    let output=compose(&bytes,SCOPE,Origin::BodyAfter,&anchor,8192).unwrap();
    assert_eq!(compose(&bytes,SCOPE,Origin::BodyAfter,&anchor,output.len()),Some(output.clone()));
    assert!(compose(&bytes,SCOPE,Origin::BodyAfter,&anchor,output.len()-1).is_none());
    let end=bytes.len();
    assert_eq!(&bytes[end-22..end-18],b"PK\x05\x06");
    assert_eq!(&bytes[end-2..end],&[0,0]);
    bytes[end-2]=1; bytes.push(b'x');
    assert!(compose(&bytes,SCOPE,Origin::BodyAfter,&anchor,8192).is_none());
}
