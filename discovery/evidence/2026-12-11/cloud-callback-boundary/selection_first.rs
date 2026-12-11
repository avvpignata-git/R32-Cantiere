// An input report is test evidence, never authority to sign in or dispatch.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
enum Provider { Codex, Antigravity }

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
enum Path { Cloud, Desktop }

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
enum Billing { Included, Metered, Unknown }

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
struct Candidate {
    provider: Provider, path: Path, billing: Billing,
    verified_account: bool, quota_available: bool,
}

fn select(requested: Provider, candidates: &[Candidate]) -> Option<Path> {
    candidates.iter().filter(|c| c.provider == requested && c.billing == Billing::Included
        && c.verified_account && c.quota_available)
        .map(|c| c.path).min_by_key(|path| if *path == Path::Cloud { 0 } else { 1 })
}

#[test]
fn cloud_not_proven_does_not_displace_verified_desktop() {
    let a = Candidate { provider: Provider::Codex, path: Path::Desktop, billing: Billing::Included,
        verified_account: true, quota_available: true };
    let b = Candidate { path: Path::Cloud, verified_account: false, ..a };
    assert_eq!(select(Provider::Codex, &[b,a]), Some(Path::Desktop));
    assert_eq!(select(Provider::Codex, &[a,Candidate{verified_account:true,..b}]), Some(Path::Cloud));
}

#[test]
fn no_cross_provider_or_metered_fallback() {
    let a = Candidate { provider: Provider::Antigravity, path: Path::Cloud, billing: Billing::Included,
        verified_account: true, quota_available: true };
    let b = Candidate { provider: Provider::Codex, billing: Billing::Metered, ..a };
    let c = Candidate { provider: Provider::Codex, billing: Billing::Unknown, ..a };
    assert_eq!(select(Provider::Codex, &[a,b,c]), None);
}
