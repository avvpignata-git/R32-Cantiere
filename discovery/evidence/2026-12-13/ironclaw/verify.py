#!/usr/bin/env python3
"""Compile only the pinned catalog/view membership logic against synthetic identifiers."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

data = Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == "1f796d011b1dcc1037ae31c0261825143b4e35cc"
text = data.decode()
parts = []
for name in ("HostPortGrant", "HostPortCatalogEntry", "HostPortCatalog", "HostPortView"):
    for kind in ("pub struct", "impl"):
        m = re.search(rf"^{kind} {name} \{{.*?^\}}", text, re.M | re.S)
        assert m, (kind, name)
        parts.append(m.group())
header = r"""
use std::collections::BTreeSet;
// Stand-ins: ID parsing, serialization, and runtime are not part of this test.
#[derive(Debug,Clone,PartialEq,Eq,PartialOrd,Ord)]
struct HostPortId(String);
impl HostPortId { fn as_str(&self)->&str { &self.0 } }
impl std::fmt::Display for HostPortId {
    fn fmt(&self, f:&mut std::fmt::Formatter<'_>)->std::fmt::Result { f.write_str(&self.0) }
}
#[derive(Debug,Clone,PartialEq,Eq)]
struct HostApiError(String);
impl HostApiError { fn invariant(v:String)->Self { Self(v) } }
"""
tests = r"""
fn id(s:&str)->HostPortId { HostPortId(s.into()) }
#[test] fn declaration_is_not_a_grant() {
    let a = id("host.source.read");
    let catalog = HostPortCatalog::new(vec![HostPortCatalogEntry::new(a.clone())]).unwrap();
    assert!(catalog.contains(&a));
    assert!(!HostPortView::empty().allows(&a));
}
#[test] fn two_views_are_independent() {
    let a = id("host.source.read");
    let b = id("host.source.inventory");
    let one = HostPortView::new(vec![HostPortGrant::new(a.clone())]).unwrap();
    let two = HostPortView::new(vec![HostPortGrant::new(b.clone())]).unwrap();
    assert!(one.allows(&a)); assert!(!one.allows(&b)); assert!(!two.allows(&a)); assert!(two.allows(&b));
    assert!(!one.allows_all([&a,&b]));
}
#[test] fn duplicate_catalog_and_grant_rejected() {
    let a = id("host.source.read");
    assert!(HostPortCatalog::new(vec![HostPortCatalogEntry::new(a.clone()),HostPortCatalogEntry::new(a.clone())]).is_err());
    assert!(HostPortView::new(vec![HostPortGrant::new(a.clone()),HostPortGrant::new(a)]).is_err());
}
#[test] fn missing_dependencies_are_deduplicated_in_request_order() {
    let a = id("host.source.read");
    let b = id("host.source.inventory");
    let c = id("host.source.anchor");
    let catalog = HostPortCatalog::new(vec![HostPortCatalogEntry::new(a.clone())]).unwrap();
    assert_eq!(catalog.missing_required([&b,&a,&c,&b]), vec![b.clone(),c]);
    assert!(catalog.validate_required([&a]).is_ok());
    assert!(catalog.validate_required([&a,&b]).is_err());
}
"""
with tempfile.TemporaryDirectory() as work:
    src = Path(work) / "probe.rs"
    out = Path(work) / "probe"
    src.write_text("\n".join(["#![allow(private_interfaces)]", header, *[("#[derive(Debug,Clone,PartialEq,Eq)]\n"+p if p.startswith("pub struct") else p) for p in parts], tests]), encoding="utf-8")
    env = {"HOME": work, "PATH": "/usr/bin:/bin"}
    subprocess.run([os.environ.get("RUSTC", "rustc"), "--edition=2024", "--test", str(src), "-o", str(out)], check=True, env=env)
    subprocess.run([str(out)], check=True, env=env)
