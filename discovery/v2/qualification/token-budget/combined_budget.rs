// Optional offline lab. The limit is for a pinned local encoding of the fixed
// message text, not API billing, runtime framing, or a provider-token promise.
use super::{measure, MESSAGE_TEMPLATE, PLACEHOLDER, MESSAGE, FRAME, INNER};
use super::super::{packet, quoted, rules, candidates, context_projection::{Extra,Layer,Projection,Stop,project_context_fit}};
use std::cell::Cell;
use std::sync::LazyLock;
use tiktoken_rs::{CoreBPE,o200k_base};

const PROFILE: &str = "o200k_base:446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d";
static ENCODER: LazyLock<Option<CoreBPE>> = LazyLock::new(|| o200k_base().ok());
#[derive(Clone,Copy)]
struct Limits { packet:usize, message:usize, frame:usize, tokens:usize }
const DEFAULT:Limits=Limits{packet:INNER,message:MESSAGE,frame:FRAME,tokens:8192};
#[derive(Debug,PartialEq,Eq)]
enum GuardStop { UnknownProfile, EncoderUnavailable, Projection(Stop) }

fn model_text(packet:&[u8])->Option<String> {
    let (begin,end)=MESSAGE_TEMPLATE.split_once(PLACEHOLDER)?;
    let mut encoded=String::new();
    quoted(&mut encoded,std::str::from_utf8(packet).ok()?);
    // The placeholder already sits inside a JSON string.
    Some([begin,&encoded[1..encoded.len()-1],end].concat())
}

fn plan<'a>(project:&str,layers:&[Layer<'_>;7],extras:&[Extra<'a>],
            profile:&str,limits:Limits,counts:&Cell<usize>) -> Result<Projection<'a>,GuardStop> {
    if profile!=PROFILE {return Err(GuardStop::UnknownProfile);}
    let encoder=ENCODER.as_ref().ok_or(GuardStop::EncoderUnavailable)?;
    project_context_fit(project,layers,extras,limits.packet,|p,l,x|Some(packet(p,l,x)),|wire|{
        if !measure(wire).is_some_and(|s|s.message<=limits.message&&s.frame_line<=limits.frame) {
            return false;
        }
        let Some(text)=model_text(wire) else {return false;};
        counts.set(counts.get()+1);
        encoder.encode_ordinary(&text).len()<=limits.tokens
    }).map_err(GuardStop::Projection)
}

fn count(wire:&[u8])->usize {
    let text=model_text(wire).unwrap();
    assert_eq!(text.len(),measure(wire).unwrap().message);
    let enc=ENCODER.as_ref().unwrap();
    let ids=enc.encode_ordinary(&text);
    assert_eq!(enc.decode_bytes(&ids).unwrap(),text.as_bytes());
    ids.len()
}

#[test]
fn required_content_passes_exact_boundaries_or_is_not_emitted() {
    let l=rules();
    let base=packet("demo-a",&l,&[]);
    let s=measure(&base).unwrap();
    let n=count(&base);
    let lim=Limits{packet:s.packet,message:s.message,frame:s.frame_line,tokens:n};
    let calls=Cell::new(0);
    assert_eq!(plan("demo-a",&l,&[],PROFILE,lim,&calls).unwrap().wire,Some(base));
    assert_eq!(calls.get(),1);
    for (limit,expected_calls) in [(Limits{packet:lim.packet-1,..lim},0),
                                   (Limits{message:lim.message-1,..lim},0),
                                   (Limits{frame:lim.frame-1,..lim},0),
                                   (Limits{tokens:lim.tokens-1,..lim},1)] {
        calls.set(0);
        assert!(plan("demo-a",&l,&[],PROFILE,limit,&calls).unwrap().wire.is_none());
        assert_eq!(calls.get(),expected_calls);
    }
    println!("mandatory: {} packet bytes / {} message bytes / {} frame bytes / {n} local tokens",s.packet,s.message,s.frame_line);
}

#[test]
fn excludes_token_heavy_extra_but_keeps_later_whole_same_length_extra() {
    let l=rules();
    let [base,foreign,draft]=candidates();
    let heavy="1".repeat(320);
    let light=" hello!!".repeat(40);
    let a=Extra{id:"x1",priority:0,abstract_text:&heavy,..base};
    let b=Extra{id:"x2",priority:1,abstract_text:&light,..base};
    let first=packet("demo-a",&l,&[a]);
    let second=packet("demo-a",&l,&[b]);
    assert_eq!(measure(&first),measure(&second));
    let (n1,n2)=(count(&first),count(&second));
    assert!(n1>n2);
    let controls=Cell::new(0);
    let chosen=plan("demo-a",&l,&[a,b,foreign,draft],PROFILE,Limits{tokens:n2,..DEFAULT},&controls).unwrap();
    assert_eq!(chosen.wire,Some(second));
    assert_eq!(chosen.omitted_for_budget,["x1"]);
    assert_eq!(chosen.not_eligible_count,2);
    assert_eq!(controls.get(),3);
    println!("optional packets of equal transport size: {n1} vs {n2} local tokens");
}

#[test]
fn unknown_profile_and_wrong_project_do_not_count_or_emit() {
    let l=rules();
    let calls=Cell::new(0);
    assert_eq!(plan("demo-a",&l,&[], "current-model",DEFAULT,&calls),Err(GuardStop::UnknownProfile));
    assert_eq!(plan("demo-b",&l,&[],PROFILE,DEFAULT,&calls),Err(GuardStop::Projection(Stop::InvalidInput)));
    assert_eq!(calls.get(),0);
}

#[test]
fn literal_text_and_reference_scope_are_unchanged() {
    let l=rules();
    let extras=candidates();
    let expected=packet("demo-a",&l,&extras[..1]);
    let n=count(&expected);
    let calls=Cell::new(0);
    let p=plan("demo-a",&l,&extras,PROFILE,Limits{tokens:n,..DEFAULT},&calls).unwrap();
    assert_eq!(p.not_eligible_count,2);
    assert_eq!(p.wire,Some(expected));
    assert_eq!(calls.get(),2);
}
