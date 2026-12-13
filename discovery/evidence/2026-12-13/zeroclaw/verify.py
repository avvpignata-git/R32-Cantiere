#!/usr/bin/env python3
"""Check upstream timing and route-attribution functions with invented local inputs."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

blob = Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(f"blob {len(blob)}\0".encode() + blob).hexdigest() == "7148f3380f219dc2c12b734ec2a2601dbac3c6c1"

def extract(pattern):
    match = re.search(pattern, blob, re.M | re.S)
    assert match, pattern
    return match.group()

decl = extract(rb"^struct ProviderFallbackRecord \{.*?^}")
method = extract(rb"^    fn new_if_true_fallback\(.*?^    }")
timers = [extract(rb"^fn " + name + rb"\(.*?^}") for name in (b"parse_stated_reset_ms", b"parse_retry_after_ms")]
prefix = br"""
use std::time::Duration;
// Stand-in for only the Display/to_string boundary; no error types or policy simulated.
mod anyhow {
    pub struct Error(pub &'static str);
    impl std::fmt::Display for Error {
        fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result { f.write_str(self.0) }
    }
}
"""
tests = br"""
use anyhow::Error;
#[test] fn retry_after_fraction_is_short_delay() {
    assert_eq!(parse_retry_after_ms(&Error("transient; Retry-After: 2.5 seconds")), Some(2500));
}
#[test] fn declared_quota_reset_is_separate() {
    let e = Error(r#"reset {"resets_in_seconds":3600}, Retry-After: 2"#);
    assert_eq!(parse_stated_reset_ms(&e), Some(3_600_000));
    assert_eq!(parse_retry_after_ms(&e), Some(2000));
}
#[test] fn absent_or_expired_reset_is_not_evidence() {
    assert_eq!(parse_stated_reset_ms(&Error("quota unknown")), None);
    assert_eq!(parse_stated_reset_ms(&Error(r#"{"resets_in_seconds":0}"#)), None);
}
#[test] fn same_candidate_retry_is_not_fallback() {
    assert!(ProviderFallbackRecord::new_if_true_fallback("p","m","p","m",false,"a","a").is_none());
}
#[test] fn later_candidate_reports_actual_route_even_same_model_name() {
    let record = ProviderFallbackRecord::new_if_true_fallback("p","m","q","m",true,"a","b").unwrap();
    assert_eq!((record.requested_provider.as_str(),record.requested_model.as_str(),record.requested_candidate.as_str()),("p","m","a"));
    assert_eq!((record.actual_provider.as_str(),record.actual_model.as_str(),record.actual_candidate.as_str()),("q","m","b"));
}
#[test] fn model_substitution_reports_fallback_even_same_candidate() {
    let record = ProviderFallbackRecord::new_if_true_fallback("p","m","p","n",false,"a","a").unwrap();
    assert_eq!(record.actual_model,"n");
}
"""
with tempfile.TemporaryDirectory() as work:
    src = Path(work) / "probe.rs"
    out = Path(work) / "probe"
    src.write_bytes(b"\n".join([prefix, decl, b"impl ProviderFallbackRecord {", method, b"}", *timers, tests]))
    env = {"HOME": work, "PATH": "/usr/bin:/bin"}
    subprocess.run([os.environ.get("RUSTC", "rustc"), "--edition=2024", "--test", str(src), "-o", str(out)], env=env, check=True)
    subprocess.run([str(out)], env=env, check=True)
