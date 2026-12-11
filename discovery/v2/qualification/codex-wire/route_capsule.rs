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
    try_preview(scope,request,provider,routes,observations,now,||Some(build())).ok()
}

#[derive(Debug, PartialEq, Eq)]
enum PreviewError { Unavailable, Context }
fn try_preview<'a>(scope:Scope<'a>, request:u64, provider:Provider, routes:[Route<'a>;2],
                    observations:&[Observation<'_>], now:u64, build:impl FnOnce()->Option<String>)
    -> Result<Preview<'a>,PreviewError> {
    if scope != FIXTURE || request == 0 { return Err(PreviewError::Unavailable) }
    let route = select(provider,routes,observations,now,5)
        .and_then(|s| s.chosen).ok_or(PreviewError::Unavailable)?;
    let envelope=build().ok_or(PreviewError::Context)?;
    Ok(Preview {binding:Binding{scope,route,request}, envelope})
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

#[cfg(test)]
mod published_rule_tests {
    use super::*;
    use route_evidence::{Condition, Path};

    #[derive(Clone, Copy, PartialEq, Eq, Debug)]
    struct Rule { revision: &'static str, text: &'static str }
    struct Brain { current: Rule, draft: Option<Rule> }
    struct RulePreview<'a> { preview: Preview<'a>, rule: Rule }
    #[derive(Debug, PartialEq, Eq)]
    enum Stop { ReloadRules, NoPreview, InvalidRules }
    const V2: Rule = Rule{revision:"v2",text:"Controlla la fonte prima di citare"};
    const V3: Rule = Rule{revision:"v3",text:"Controlla fonte e nota prima di citare"};
    const DRAFT: Rule = Rule{revision:"v3",text:"NON USARE LA BOZZA"};
    const C: Route<'static> = Route {provider:Provider::Codex,path:Path::Cloud,profile:"cloud-fixture",bucket:"group-1"};
    const D: Route<'static> = Route {path:Path::Desktop,profile:"desktop-fixture",..C};
    const OK: &str = "P2|Confronta la nota|OK";

    fn run(brain:&Brain, expected:&str, route:Route<'static>) -> Result<RulePreview<'static>,Stop> {
        let rule=brain.current;
        if rule.revision != expected { return Err(Stop::ReloadRules) }
        let observation=Observation{route,at:20,valid_until:24,condition:Condition::IncludedAvailable};
        let preview=try_preview(FIXTURE,17,Provider::Codex,[C,D],&[observation],20,
            ||rust_capsule_first::fixture_with_rules(rule.revision,rule.text)).map_err(|e| match e {
                PreviewError::Unavailable => Stop::NoPreview,
                PreviewError::Context => Stop::InvalidRules,
            })?;
        Ok(RulePreview{preview,rule})
    }

    fn result<'a>(p:&RulePreview<'_>, brain:&Brain, reply:SimReply<'a>) -> Result<&'a str,Stop> {
        if p.rule != brain.current {return Err(Stop::ReloadRules)}
        accept(&p.preview,FIXTURE,reply).ok_or(Stop::NoPreview)
    }

    fn synthetic_reply(p:&RulePreview<'static>) -> SimReply<'static> {
        let b=&p.preview.binding;
        SimReply{origin:Binding{scope:b.scope,route:b.route,request:b.request},completed:true,text:OK}
    }

    #[test] fn both_routes_receive_current_rule_and_no_draft() {
        let b=Brain{current:V2,draft:Some(DRAFT)};
        let d=run(&b,"v2",D).unwrap();
        let c=run(&b,"v2",C).unwrap();
        assert_eq!(d.preview.envelope,c.preview.envelope);
        assert!(d.preview.envelope.contains(V2.text));
        assert!(!d.preview.envelope.contains(b.draft.unwrap().text));
        assert_eq!(result(&c,&b,synthetic_reply(&c)),Ok(OK));
    }
    #[test] fn publication_updates_both_routes_without_adapter_change() {
        let b=Brain{current:V3,draft:None};
        for route in [C,D] {
            let p=run(&b,"v3",route).unwrap();
            assert!(p.preview.envelope.contains(V3.text));
            assert!(!p.preview.envelope.contains(V2.text));
            assert_eq!(p.preview.binding.scope.revision,"v2");
            assert_eq!(p.rule.revision,"v3");
        }
    }
    #[test] fn old_request_and_in_flight_response_require_refresh() {
        let old=Brain{current:V2,draft:Some(DRAFT)};
        let new=Brain{current:V3,draft:None};
        for route in [C,D] {
            let p=run(&old,"v2",route).unwrap();
            assert!(matches!(run(&new,"v2",route),Err(Stop::ReloadRules)));
            assert_eq!(result(&p,&new,synthetic_reply(&p)),Err(Stop::ReloadRules));
        }
    }
    #[test] fn draft_update_does_not_invalidate_current_work() {
        let old=Brain{current:V2,draft:None};
        let edit=Brain{current:V2,draft:Some(DRAFT)};
        let p=run(&old,"v2",C).unwrap();
        assert_eq!(result(&p,&edit,synthetic_reply(&p)),Ok(OK));
    }
    #[test] fn different_published_text_under_same_revision_is_not_equivalent() {
        let old=Brain{current:V2,draft:None};
        let impossible=Brain{current:Rule{text:V3.text,..V2},draft:None};
        let p=run(&old,"v2",D).unwrap();
        assert_eq!(result(&p,&impossible,synthetic_reply(&p)),Err(Stop::ReloadRules));
    }
    #[test] fn invalid_rule_never_produces_preview() {
        let b=Brain{current:Rule{text:"",..V2},draft:None};
        assert!(matches!(run(&b,"v2",D),Err(Stop::InvalidRules)));
    }
}
