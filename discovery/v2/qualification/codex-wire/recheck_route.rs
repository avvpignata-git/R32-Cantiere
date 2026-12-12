// Trusted synthetic fixture adapter for the existing R33 Rust evidence gate.
#[allow(dead_code)]
mod route_evidence;
use route_evidence::{Condition, Observation, Path, Provider, Route, assess};
const C:Route<'static>=Route{provider:Provider::Codex,path:Path::Cloud,profile:"cloud-fixture",bucket:"included-fixture"};
const D:Route<'static>=Route{path:Path::Desktop,profile:"desktop-fixture",..C};
fn route(s:&str)->Option<Route<'static>>{
    match s{
        "cloud"=>Some(C),"desktop"=>Some(D),
        "other-profile"=>Some(Route{profile:"other-fixture",..D}),
        "other-bucket"=>Some(Route{bucket:"other-fixture",..D}),_=>None,
    }
}
fn number(s:&str)->Option<u64>{
    if s.len()>12||s.is_empty()||!s.bytes().all(|b|b.is_ascii_digit()){return None}
    s.parse().ok()
}
fn run()->Option<()>{
    let mut args=std::env::args().skip(1);
    let target=match args.next()?.as_str(){"cloud"=>C,"desktop"=>D,_=>return None};
    let now=number(&args.next()?)?;
    let mut observations=Vec::new();
    for row in args {
        if row.len()>96||observations.len()==8{return None}
        let mut f=row.split(':');
        let report_route=route(f.next()?)?;
        let at=number(f.next()?)?;
        let valid_until=number(f.next()?)?;
        let condition=match f.next()?{
            "available"=>Condition::IncludedAvailable,"empty"=>Condition::NoQuota,
            "metered"=>Condition::Metered,"unverified"=>Condition::Unverified,_=>return None,
        };
        if f.next().is_some(){return None}
        observations.push(Observation{route:report_route,at,valid_until,condition});
    }
    println!("{:?}",assess(target,&observations,now,5));
    Some(())
}
fn main(){ if run().is_none(){std::process::exit(2);} }
