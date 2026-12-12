// Synthetic citation qualification, not a document ingestion service.
#[allow(dead_code,unused_imports)]
mod text;
use craft_pdf::{OpenOptions,interpret::InterpreterSettings,open_slice_with_options};
use sha2::{Digest,Sha256};
use std::{io::Read,ops::Range,path::Path};

const ENGINE:&str="pdfcraft:48e99a2f6ba1c27626429a0589dc7c504a3ab8a4/craft-libs:9888a585552d872ec94734daf064f96a0a25c41e/glyph-range-v1";
const CAP:usize=16_384;
#[derive(Clone,Copy,PartialEq,Eq)]
struct Scope<'a>{project:&'a str, document:&'a str, revision:&'a str}
struct Key<'a>{scope:Scope<'a>,page:usize,sha:[u8;32],glyphs:Range<usize>,wording:&'a str,engine:&'a str}
fn digest(b:&[u8])->[u8;32]{Sha256::digest(b).into()}
fn page_text(bytes:&[u8],page:usize)->Option<text::PageText>{
    let opts=OpenOptions{max_input_bytes:CAP,..OpenOptions::default()};
    let p=open_slice_with_options(bytes,None,&opts).ok()?;
    text::extract_page(&p,page.checked_sub(1)?,&InterpreterSettings::default())
}
fn exact(t:&text::PageText,g:&Range<usize>,wording:&str)->Option<String>{
    if t.truncated||wording.is_empty()||g.start>=g.end||g.end>t.glyphs.len(){return None}
    let s=t.text_of(g.clone());
    (s==wording).then_some(s)
}
fn unique(t:&text::PageText,wording:&str)->Option<Range<usize>>{
    if t.truncated||wording.is_empty(){return None}
    let ranges=t.find_opts_limited(wording,true,true,2);
    let [range]=ranges.as_slice() else{return None};
    exact(t,range,wording)?;
    Some(range.clone())
}
fn resolved(bytes:&[u8],now:Scope<'_>,page:usize,k:&Key<'_>)->Option<String>{
    if bytes.len()>CAP||now!=k.scope||page!=k.page||k.engine!=ENGINE||digest(bytes)!=k.sha {return None}
    exact(&page_text(bytes,page)?,&k.glyphs,k.wording)
}
fn read(path:&Path)->Vec<u8>{
    let mut b=Vec::new();
    std::fs::File::open(path).unwrap().take((CAP+1) as u64).read_to_end(&mut b).unwrap();
    assert!(b.len()<=CAP);
    b
}
fn main(){
    let mut args=std::env::args_os().skip(1);
    let bytes=read(Path::new(&args.next().unwrap()));
    let duplicate=read(Path::new(&args.next().unwrap()));
    assert!(args.next().is_none());
    let scope=Scope{project:"demo-a",document:"source-pdf",revision:"v1"};
    let phrase="quindici giorni";
    let p1=page_text(&bytes,1).unwrap();
    let p2=page_text(&bytes,2).unwrap();
    let range=unique(&p1,phrase).unwrap();
    assert_eq!(unique(&p2,phrase),Some(range.clone()));
    let key=Key{scope,page:1,sha:digest(&bytes),glyphs:range.clone(),wording:phrase,engine:ENGINE};
    assert_eq!(resolved(&bytes,scope,1,&key).as_deref(),Some(phrase));
    assert!(resolved(&bytes,scope,2,&key).is_none());
    let second=Key{page:2,glyphs:range.clone(),..key};
    assert_eq!(resolved(&bytes,scope,2,&second).as_deref(),Some(phrase));
    println!("PAGE | same phrase and span on two pages; wrong page cannot substitute");
    let mut changed=bytes.clone();changed.extend_from_slice(b"% fixture variant\n");
    assert!(resolved(&changed,scope,1,&key).is_none());
    let fresh=Key{sha:digest(&changed),glyphs:range.clone(),..key};
    assert_eq!(resolved(&changed,scope,1,&fresh).as_deref(),Some(phrase));
    println!("DIGEST | valid same-word revision still requires fresh byte identity");
    for wrong in [Scope{project:"demo-b",..scope},Scope{revision:"v2",..scope},
                  Scope{document:"other-pdf",..scope}] {
        assert!(resolved(&bytes,wrong,1,&key).is_none());
    }
    let old_engine=Key{engine:"different-glyph-coordinate-system",glyphs:range.clone(),..key};
    assert!(resolved(&bytes,scope,1,&old_engine).is_none());
    let wrong_span=Key{glyphs:range.start..usize::MAX,..key};
    assert!(resolved(&bytes,scope,1,&wrong_span).is_none());
    println!("SCOPE | mismatched project, revision, document, extractor and span rejected");
    let d=page_text(&duplicate,1).unwrap();
    let matches=d.find_opts_limited(phrase,true,true,2);
    assert_eq!(matches.len(),2);
    assert!(unique(&d,phrase).is_none());
    let explicit=Key{sha:digest(&duplicate),glyphs:matches[1].clone(),..key};
    assert_eq!(resolved(&duplicate,scope,1,&explicit).as_deref(),Some(phrase));
    println!("AMBIGUITY | repeated matches require an explicit occurrence");
    let mut incomplete=p1.clone(); incomplete.truncated=true;
    assert!(exact(&incomplete,&range,phrase).is_none());
    assert!(unique(&incomplete,phrase).is_none());
    println!("INCOMPLETE | synthetic partial-text flag blocks matching and resolution");
}
