// DOCX-only laboratory probe for a single synthetic paragraph and linked footnote.
use craft_wordmodel::{Document, InlineObject, Paragraph, PartKind, RevisionKind};
use std::fs;

#[derive(Clone, Copy, PartialEq, Eq)]
enum View { Before, After }

fn body(p:&Paragraph, doc:&Document, view:View) -> Option<String> {
    let mut at=0usize;
    let mut out=String::new();
    for run in &p.runs {
        let end=at.checked_add(run.len)?;
        let text=p.text.get(at..end)?;
        let keep=match (run.props.ins,run.props.del) {
            (None,None)=>true,
            (Some(i),None) if doc.revisions.get(i as usize)?.kind==RevisionKind::Insert => view==View::After,
            (None,Some(i)) if doc.revisions.get(i as usize)?.kind==RevisionKind::Delete => view==View::Before,
            _=>return None,
        };
        if keep {out.extend(text.chars().filter(|ch| *ch!='\u{fffc}'));}
        at=end;
    }
    (at==p.text.len()).then_some(out)
}

fn note<'a>(parent:&Paragraph,doc:&'a Document)->Option<&'a str>{
    let [InlineObject::NoteRef{id,..}] = parent.objects.as_slice() else { return None };
    if parent.text.matches('\u{fffc}').count()!=1{return None}
    let part=doc.parts.get(id)?;
    if part.kind!=PartKind::Footnote{return None}
    let [block]=part.blocks.as_slice() else {return None};
    let p=block.as_para()?;
    if !p.objects.is_empty() || p.runs.iter().any(|r|r.props.ins.is_some()||r.props.del.is_some()){
        return None;
    }
    Some(&p.text)
}

#[test]
fn report_stories_from_donor_model_without_rewriting() {
    let path=std::env::var("R33_DOCX_FIXTURE").expect("synthetic fixture only");
    let bytes=fs::read(&path).unwrap();
    let doc=craft_docx::read(&bytes).unwrap();
    assert!(doc.skipped_parts.is_empty());
    let [block]=doc.body.as_slice() else {panic!("expected exactly one body paragraph")};
    let p=block.as_para().unwrap();
    let before=body(p,&doc,View::Before).unwrap();
    let after=body(p,&doc,View::After).unwrap();
    let footnote=note(p,&doc).unwrap();
    println!("R33_STORY body/0/before\t{before}");
    println!("R33_STORY body/0/after\t{after}");
    println!("R33_STORY body/0/linked-footnote/0\t{footnote}");
    assert!(!before.contains(footnote));
    assert_ne!(after,footnote);
    let mut detached=p.clone();
    detached.objects.clear();
    assert_eq!(note(&detached,&doc),None);
    assert_eq!(fs::read(&path).unwrap(),bytes);
}

#[path="support/story_anchor.rs"]
mod story_anchor;
