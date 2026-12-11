// R33 offline composition of actual context projection with synthetic route evidence.
mod route_evidence;
mod rust_capsule_first;
use route_evidence::{Observation, Provider, Route, select};

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
struct Scope<'a> { project: &'a str, revision: &'a str }
const FIXTURE: Scope<'static> = Scope {project:"demo-a", revision:"v2"};

#[derive(PartialEq, Eq, Debug)]
struct Binding<'a> { scope:Scope<'a>, route:Route<'a>, request:u64 }

struct Preview<'a> { binding:Binding<'a>, envelope:String }

fn make_preview<'a>(scope:Scope<'a>, request:u64, provider:Provider, routes:[Route<'a>;2],
                    observations:&[Observation<'_>], now:u64, build:impl FnOnce()->String)
    -> Option<Preview<'a>> {
    if scope != FIXTURE || request == 0 { return None }
    let route = select(provider,routes,observations,now,5)?.chosen?;
    Some(Preview {binding:Binding{scope,route,request}, envelope:build()})
}

struct SimReply<'a> { origin:Binding<'a>, completed:bool, text:&'a str }
fn accept<'a>(preview:&Preview<'_>, active_scope:Scope<'_>, reply:SimReply<'a>) -> Option<&'a str> {
    (preview.binding.scope == active_scope && preview.binding == reply.origin
      && reply.completed && reply.text == "P2|Confronta la nota|OK").then_some(reply.text)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::cell::Cell;
    use route_evidence::{Condition, Path};
    const C:Route<'static>=Route{provider:Provider::Codex,path:Path::Cloud,profile:"cloud-fixture",bucket:"group-1"};
    const D:Route<'static>=Route{path:Path::Desktop,profile:"desktop-fixture",..C};
    const OK:&str="P2|Confronta la nota|OK";
    fn report(route:Route<'static>, condition:Condition)->Observation<'static> {
        Observation{route,at:20,valid_until:24,condition}
    }
    fn good()->Preview<'static> {
        make_preview(FIXTURE,17,Provider::Codex,[C,D],&[report(D,Condition::IncludedAvailable)],20,
                     rust_capsule_first::fixture_capsule).unwrap()
    }
    fn reply_of(p:&Preview<'static>)->SimReply<'static> {
        SimReply{origin:Binding{scope:p.binding.scope,route:p.binding.route,request:p.binding.request},
                 completed:true,text:OK}
    }
    #[test] fn exact_same_rust_capsule_on_both_routes() {
        let d=good();
        let cloud=make_preview(FIXTURE,18,Provider::Codex,[C,D],
            &[report(D,Condition::IncludedAvailable),report(C,Condition::IncludedAvailable)],20,
            rust_capsule_first::fixture_capsule).unwrap();
        assert_eq!((d.binding.route,cloud.binding.route),(D,C));
        assert_eq!(d.envelope, cloud.envelope);
        assert!(d.envelope.contains("Nota di prova") && !d.envelope.contains("NON INOLTRARE"));
        assert!(d.envelope.contains(r#""procedure":"P2""#) && d.envelope.contains(r#""revision":"v2""#));
        assert_eq!(accept(&d,FIXTURE,reply_of(&d)),Some(OK));
        assert_eq!(accept(&cloud,FIXTURE,reply_of(&cloud)),Some(OK));
    }
    #[test] fn missing_quota_and_stale_quota_never_build_context() {
        for (now, observations) in [(20,vec![]),(24,vec![report(D,Condition::IncludedAvailable)]),
            (20,vec![report(C,Condition::Metered),report(D,Condition::NoQuota)])] {
            assert!(make_preview(FIXTURE,17,Provider::Codex,[C,D],&observations,now,
                                 ||panic!("context unexpectedly built")).is_none());
        }
    }
    #[test] fn wrong_initial_scope_never_builds_context() {
        for scope in [Scope{project:"demo-b",..FIXTURE}, Scope{revision:"v1",..FIXTURE}] {
            assert!(make_preview(scope,17,Provider::Codex,[C,D],&[report(D,Condition::IncludedAvailable)],20,
                                 ||panic!("context unexpectedly built")).is_none());
        }
    }
    #[test] fn successful_preview_builds_context_once() {
        let calls=Cell::new(0);
        let p=make_preview(FIXTURE,17,Provider::Codex,[C,D],&[report(D,Condition::IncludedAvailable)],20,
                           ||{calls.set(calls.get()+1);rust_capsule_first::fixture_capsule()});
        assert!(p.is_some());
        assert_eq!(calls.get(),1);
    }
    #[test] fn stale_or_foreign_active_scope_discards_same_text() {
        let p=good();
        for changed in [Scope{project:"demo-b",..FIXTURE},Scope{revision:"v3",..FIXTURE}] {
            assert!(accept(&p,changed,reply_of(&p)).is_none());
        }
    }
    #[test] fn wrong_route_or_request_does_not_inherit_the_reply() {
        let p=good();
        for route in [C,Route{profile:"other",..D},Route{bucket:"other",..D},
                      Route{provider:Provider::Antigravity,..D}] {
            let mut r=reply_of(&p);
            r.origin.route=route;
            assert!(accept(&p,FIXTURE,r).is_none());
        }
        let mut r=reply_of(&p);
        r.origin.request=18;
        assert!(accept(&p,FIXTURE,r).is_none());
        let mut r=reply_of(&p);
        r.origin.scope=Scope{revision:"v3",..FIXTURE};
        assert!(accept(&p,FIXTURE,r).is_none());
    }
    #[test] fn incomplete_and_changed_text_never_count_as_an_answer() {
        let p=good();
        assert!(accept(&p,FIXTURE,SimReply{completed:false,..reply_of(&p)}).is_none());
        assert!(accept(&p,FIXTURE,SimReply{text:"P2|Confronta la nota|OK\n",..reply_of(&p)}).is_none());
    }
}
