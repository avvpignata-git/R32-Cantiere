// R33 experiment only: one fixed body paragraph and its single linked note.
mod source_slice;
use super::{body,note,View};
use std::{io::Write,ops::Range,process::{Command,Stdio}};

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
enum Origin { BodyBefore, BodyAfter, LinkedFootnote }

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
struct Scope<'a> { project:&'a str, document:&'a str, revision:&'a str }

struct Anchor<'a> {
    scope:Scope<'a>, origin:Origin, archive_sha256:&'a str, bytes:Range<usize>, wording:&'a str
}

fn hash(input:&[u8])->Option<String> {
    let mut child=Command::new("/usr/bin/sha256sum").arg("-").env_clear().env("LC_ALL","C")
        .stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::null()).spawn().ok()?;
    let wrote=child.stdin.take()?.write_all(input).is_ok();
    let output=child.wait_with_output().ok()?;
    if !wrote || !output.status.success(){return None}
    let line=String::from_utf8(output.stdout).ok()?;
    let digest=line.strip_suffix("  -\n")?;
    (digest.len()==64 && digest.bytes().all(|x| matches!(x,b'0'..=b'9'|b'a'..=b'f')))
        .then(||digest.to_owned())
}

fn resolve(archive:&[u8], current:Scope<'_>, requested:Origin, anchor:&Anchor<'_>)->Option<String> {
    if archive.is_empty() || archive.len()>65_536 || anchor.scope!=current || anchor.origin!=requested
        || anchor.wording.is_empty() || hash(archive)?!=anchor.archive_sha256 {return None}
    let doc=craft_docx::read(archive).ok()?;
    if !doc.skipped_parts.is_empty(){return None}
    let [block]=doc.body.as_slice() else {return None};
    let p=block.as_para()?;
    let material=match anchor.origin {
        Origin::BodyBefore=>body(p,&doc,View::Before)?,
        Origin::BodyAfter=>body(p,&doc,View::After)?,
        Origin::LinkedFootnote=>note(p,&doc)?.to_owned(),
    };
    let quote=source_slice::checked_passage(material.as_bytes(),anchor.bytes.start,anchor.bytes.end)?;
    (quote==anchor.wording).then(||quote.to_owned())
}

const SCOPE:Scope<'_>=Scope{project:"demo-a",document:"fixture-word",revision:"v1"};
const SHA:&str="c5ef8879a00120bedb6210d7fe87778c8e4e13c20a5249ad6cbecbc76decc3da";
const WORDS:&str="quindici giorni";
const PREFIX:&str="Il termine è di ";
fn fixture()->Vec<u8>{std::fs::read(std::env::var("R33_DOCX_FIXTURE").unwrap()).unwrap()}
fn body_anchor()->Anchor<'static>{
    Anchor{scope:SCOPE,origin:Origin::BodyAfter,archive_sha256:SHA,
        bytes:PREFIX.len()..PREFIX.len()+WORDS.len(),wording:WORDS}
}
fn note_anchor()->Anchor<'static>{
    Anchor{origin:Origin::LinkedFootnote,bytes:0..WORDS.len(),..body_anchor()}
}

#[test]
fn same_words_have_two_distinct_sources() {
    let a=fixture();
    for (anchor,wrong) in [(body_anchor(),Origin::LinkedFootnote),(note_anchor(),Origin::BodyAfter)] {
        assert_eq!(resolve(&a,SCOPE,anchor.origin,&anchor).as_deref(),Some(WORDS));
        assert_eq!(resolve(&a,SCOPE,wrong,&anchor),None);
    }
}
#[test]
fn before_revision_does_not_inherit_words_from_after() {
    let a=fixture();
    let prior=Anchor{origin:Origin::BodyBefore,wording:"trenta giorni",
                bytes:PREFIX.len()..PREFIX.len()+"trenta giorni".len(),..body_anchor()};
    assert_eq!(resolve(&a,SCOPE,Origin::BodyBefore,&prior).as_deref(),Some("trenta giorni"));
    let wrong=Anchor{origin:Origin::BodyBefore,..body_anchor()};
    assert_eq!(resolve(&a,SCOPE,Origin::BodyBefore,&wrong),None);
}
#[test]
fn changed_package_is_rejected_even_with_same_project_revision_and_wording() {
    let mut bytes=fixture();
    let end=bytes.len();
    assert_eq!(&bytes[end-22..end-18],b"PK\x05\x06");
    assert_eq!(&bytes[end-2..end],&[0,0]);
    bytes[end-2]=1; bytes.push(b'x'); // a valid ZIP comment, no text changes
    assert_eq!(resolve(&bytes,SCOPE,Origin::BodyAfter,&body_anchor()),None);
    let digest=hash(&bytes).unwrap();
    let fresh=Anchor{archive_sha256:&digest,..body_anchor()};
    assert_eq!(resolve(&bytes,SCOPE,Origin::BodyAfter,&fresh).as_deref(),Some(WORDS));
}
#[test]
fn wrong_project_document_or_revision_never_matches() {
    let bytes=fixture();
    for scope in [Scope{project:"demo-b",..SCOPE},Scope{document:"other-word",..SCOPE},
                  Scope{revision:"v2",..SCOPE}] {
        assert_eq!(resolve(&bytes,scope,Origin::BodyAfter,&body_anchor()),None);
    }
}
#[test]
fn refuses_half_unicode_character_and_non_verbatim_phrase() {
    let bytes=fixture();
    let e=PREFIX.find('è').unwrap();
    let split=Anchor{wording:"è",bytes:(e+1)..(e+2),..body_anchor()};
    assert_eq!(resolve(&bytes,SCOPE,Origin::BodyAfter,&split),None);
    let exact=Anchor{bytes:e..e+"è".len(),..split};
    assert_eq!(resolve(&bytes,SCOPE,Origin::BodyAfter,&exact).as_deref(),Some("è"));
    let para=Anchor{wording:"15 giorni",..body_anchor()};
    assert_eq!(resolve(&bytes,SCOPE,Origin::BodyAfter,&para),None);
}
