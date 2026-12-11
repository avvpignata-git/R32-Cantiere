// R33 offline probe. Does not read an account, sign in, or send a request.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Provider { Codex, Antigravity }

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Path { Cloud, Desktop }

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub struct Route<'a> {
    pub provider: Provider,
    pub path: Path,
    // These are opaque fixture labels, not identities or credentials.
    pub profile: &'a str,
    pub bucket: &'a str,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Condition { IncludedAvailable, NoQuota, Metered, Unverified }

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub struct Observation<'a> {
    pub route: Route<'a>,
    pub at: u64,
    pub valid_until: u64,
    pub condition: Condition,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum Evidence { Ready, Missing, FutureOrInvalid, Stale, Conflicting, NoQuota, Metered, Unverified }

pub fn assess(route: Route<'_>, reports: &[Observation<'_>], now: u64, max_age: u64) -> Evidence {
    // All observations must come from the trusted local caller. Never parse third-party text here.
    let matching = || reports.iter().filter(|r| r.route == route);
    if matching().any(|r| r.at > now || r.valid_until <= r.at) {
        return Evidence::FutureOrInvalid;
    }
    let Some(last) = matching().max_by_key(|r| r.at) else { return Evidence::Missing };
    if matching().any(|r| r.at == last.at && r != last) {
        return Evidence::Conflicting;
    }
    if now - last.at > max_age || now >= last.valid_until {
        return Evidence::Stale;
    }
    match last.condition {
        Condition::IncludedAvailable => Evidence::Ready,
        Condition::NoQuota => Evidence::NoQuota,
        Condition::Metered => Evidence::Metered,
        Condition::Unverified => Evidence::Unverified,
    }
}

#[derive(Debug, Eq, PartialEq)]
pub struct Selection<'a> {
    pub chosen: Option<Route<'a>>,
    pub cloud: Evidence,
    pub desktop: Evidence,
}

pub fn select<'a>(provider: Provider, routes: [Route<'a>; 2], reports: &[Observation<'_>],
                  now: u64, max_age: u64) -> Option<Selection<'a>> {
    let [cloud, desktop] = routes;
    if cloud.path != Path::Cloud || desktop.path != Path::Desktop
        || routes.iter().any(|r| r.provider != provider || r.profile.is_empty() || r.bucket.is_empty()) {
        return None;
    }
    let c = assess(cloud, reports, now, max_age);
    let d = assess(desktop, reports, now, max_age);
    let chosen = match (c,d) {
        (Evidence::Ready, _) => Some(cloud),
        (_, Evidence::Ready) => Some(desktop),
        _ => None,
    };
    Some(Selection { chosen, cloud: c, desktop: d })
}

#[cfg(test)]
mod tests {
    use super::*;
    const CLOUD: Route<'static> = Route {provider: Provider::Codex, path:Path::Cloud, profile:"cloud-fixture", bucket:"group-1"};
    const DESKTOP: Route<'static> = Route {path:Path::Desktop, profile:"desktop-fixture", ..CLOUD};
    fn report(route: Route<'static>, at: u64, condition: Condition) -> Observation<'static> {
        Observation {route,at,valid_until:at+10,condition}
    }
    fn pick(rs:&[Observation<'_>]) -> Selection<'static> {
        select(Provider::Codex,[CLOUD,DESKTOP],rs,20,5).unwrap()
    }
    use Condition::*;
    #[test] fn prefers_cloud_only_with_evidence() {
        let c=report(CLOUD,20,IncludedAvailable);
        let d=report(DESKTOP,20,IncludedAvailable);
        assert_eq!(pick(&[d]).chosen,Some(DESKTOP));
        assert_eq!(pick(&[d,c]).chosen,Some(CLOUD));
    }
    #[test] fn no_subscription_guess() {
        let c=report(CLOUD,20,Metered);
        let d=report(DESKTOP,20,Unverified);
        assert_eq!(pick(&[c,d]),Selection{chosen:None,cloud:Evidence::Metered,desktop:Evidence::Unverified});
    }
    #[test] fn latest_observation_supersedes_even_when_restrictive() {
        let prior=report(CLOUD,18,IncludedAvailable);
        let later=report(CLOUD,19,NoQuota);
        for rs in [[prior,later],[later,prior]] {
            let p=pick(&rs);
            assert_eq!(p.chosen,None);
            assert_eq!(p.cloud,Evidence::NoQuota);
        }
    }
    #[test] fn conflicting_latest_observations_are_order_independent() {
        let a=report(CLOUD,19,IncludedAvailable);
        let b=Observation{valid_until:28,..a};
        assert_eq!(pick(&[a,b]).cloud,Evidence::Conflicting);
        assert_eq!(pick(&[b,a]).cloud,Evidence::Conflicting);
        assert_eq!(pick(&[a,a]).chosen,Some(CLOUD));
        let c=report(CLOUD,19,Metered);
        assert_eq!(pick(&[a,c]).cloud,Evidence::Conflicting);
    }
    #[test] fn independent_desktop_can_still_qualify() {
        let a=report(CLOUD,19,IncludedAvailable);
        let b=report(CLOUD,19,NoQuota);
        let d=report(DESKTOP,19,IncludedAvailable);
        assert_eq!(pick(&[a,b,d]),Selection{chosen:Some(DESKTOP),cloud:Evidence::Conflicting,desktop:Evidence::Ready});
    }
    #[test] fn exact_profile_bucket_path_provider() {
        for route in [Route{profile:"other",..CLOUD},Route{bucket:"other",..CLOUD},
                      Route{path:Path::Desktop,..CLOUD},Route{provider:Provider::Antigravity,..CLOUD}] {
            assert_eq!(pick(&[report(route,20,IncludedAvailable)]),
                       Selection{chosen:None,cloud:Evidence::Missing,desktop:Evidence::Missing});
        }
        assert!(select(Provider::Antigravity,[CLOUD,DESKTOP],&[],20,5).is_none());
        assert!(select(Provider::Codex,[DESKTOP,CLOUD],&[],20,5).is_none());
        assert!(select(Provider::Codex,[CLOUD,Route{profile:"",..DESKTOP}],&[],20,5).is_none());
    }
    #[test] fn age_window_and_expiry_are_distinct() {
        assert_eq!(pick(&[report(CLOUD,15,IncludedAvailable)]).chosen,Some(CLOUD));
        assert_eq!(pick(&[report(CLOUD,14,IncludedAvailable)]).cloud,Evidence::Stale);
        let a=Observation{valid_until:20,..report(CLOUD,19,IncludedAvailable)};
        let prior=report(CLOUD,18,IncludedAvailable);
        assert_eq!(pick(&[a,prior]).cloud,Evidence::Stale);
    }
    #[test] fn invalid_or_future_same_route_never_qualifies() {
        let a=report(CLOUD,20,IncludedAvailable);
        assert_eq!(pick(&[a,report(CLOUD,21,NoQuota)]).cloud,Evidence::FutureOrInvalid);
        assert_eq!(pick(&[a,Observation{valid_until:19,..a}]).cloud,Evidence::FutureOrInvalid);
    }
}
