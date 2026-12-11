// R33 offline comparison with the existing fixed Codex laboratory envelope.
// These constants are for the fixture only, not service-provided limits.
use super::{packet,rules,candidates};
use super::context_projection::{Extra,Layer,Projection,project_context_fit};

const INNER:usize=4096;
const MESSAGE:usize=8192;
const FRAME:usize=8192;
const PLACEHOLDER:&str="context-placeholder";
const MESSAGE_TEMPLATE:&str=r#"{"project":"demo-a","revision":"v2","procedure":"P2","context":"context-placeholder","nextStep":"Riscontra la citazione"}"#;
const FRAME_TEMPLATE:&str=r#"{"method":"turn/start","id":1,"params":{"threadId":"fixture_thread","input":[{"type":"text","text":"context-placeholder"}]}}"#;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
struct Sizes {packet:usize,message:usize,frame_line:usize}
fn json_extra(input:&[u8])->usize {
    input.iter().filter(|&&b| matches!(b,b'"'|b'\\')).count()
}
fn measure(context:&[u8])->Option<Sizes> {
    if std::str::from_utf8(context).is_err() || context.iter().any(|b|*b<32){return None}
    let inner=context.len();
    let esc=json_extra(context);
    let message=MESSAGE_TEMPLATE.len()-PLACEHOLDER.len()+inner+esc;
    let message_esc=json_extra(MESSAGE_TEMPLATE.as_bytes())+esc*2;
    let frame_line=FRAME_TEMPLATE.len()-PLACEHOLDER.len()+message+message_esc+1;
    Some(Sizes{packet:inner,message,frame_line})
}
fn plan<'a>(layers:&[Layer<'_>;7],xs:&[Extra<'a>],frame:usize)->Projection<'a> {
    project_context_fit("demo-a",layers,xs,INNER,|p,l,x|Some(packet(p,l,x)),
       |b|measure(b).is_some_and(|s|s.message<=MESSAGE&&s.frame_line<=frame)).unwrap()
}

fn escape_heavy()->String { "\\\"".repeat(730) }
fn clean_heavy()->String { "è".repeat(1460) }

#[cfg(not(test))]
pub(super) fn emit() {
    let l=rules();
    let x=candidates();
    let escaped=escape_heavy();
    let clean=clean_heavy();
    let e=Extra{id:"escape",abstract_text:&escaped,..x[0]};
    let c=Extra{id:"clean",abstract_text:&clean,..x[0]};
    for (name,b) in [("base",packet("demo-a",&l,&[])),("normal",packet("demo-a",&l,&x[..1])),
        ("escaped",packet("demo-a",&l,&[e])),("multibyte",packet("demo-a",&l,&[c]))] {
        let s=measure(&b).unwrap();
        println!("{name}\t{}\t{}\t{}\t{}",s.packet,s.message,s.frame_line,String::from_utf8(b).unwrap());
    }
    let final_plan=plan(&l,&[e,c],FRAME);
    assert_eq!(final_plan.omitted_for_budget,["escape"]);
    assert_eq!(final_plan.wire,Some(packet("demo-a",&l,&[c])));
}

#[test]
fn similar_packet_bytes_different_final_sizes_and_no_partial_optional() {
    let l=rules();let x=candidates();
    let escaped=escape_heavy();let clean=clean_heavy();
    assert_eq!(escaped.len(),clean.len()/2);
    let e=Extra{id:"escape",abstract_text:&escaped,..x[0]};
    let c=Extra{id:"clean",abstract_text:&clean,..x[0]};
    let eb=packet("demo-a",&l,&[e]);let cb=packet("demo-a",&l,&[c]);
    let em=measure(&eb).unwrap();let cm=measure(&cb).unwrap();
    // Similar packet size: one escaped-heavy source, one same serialized footprint in UTF-8.
    assert_eq!(em.packet,cm.packet+1);
    assert!(em.packet<INNER && em.frame_line>FRAME);
    assert!(cm.frame_line<FRAME);
    let binding=[e,c];
    let plan=plan(&l,&binding,FRAME);
    assert_eq!(plan.omitted_for_budget,["escape"]);
    assert_eq!(plan.wire,Some(cb));
}
#[test]
fn exact_outer_line_boundary_keeps_mandatory_whole_or_nothing() {
    let l=rules();let x=candidates();
    let base=packet("demo-a",&l,&[]);
    let boundary=measure(&base).unwrap().frame_line;
    let refused=plan(&l,&x,boundary-1);
    assert!(refused.wire.is_none());
    let accepted=plan(&l,&x,boundary);
    assert_eq!(accepted.wire,Some(base));
    assert_eq!(accepted.omitted_for_budget,["local"]);
    assert_eq!(accepted.not_eligible_count,2);
}
#[test]
fn required_content_that_fails_only_the_frame_is_stopped() {
    let mut l=rules();
    let text=escape_heavy();
    l[0].text=&text;
    let m=measure(&packet("demo-a",&l,&[])).unwrap();
    assert!(m.packet<INNER && m.frame_line>FRAME);
    assert!(plan(&l,&[],FRAME).wire.is_none());
}
