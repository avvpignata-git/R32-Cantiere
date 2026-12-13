#!/usr/bin/env python3
"""Verify the immutable Rig blob and compile only its std-only fingerprint primitive."""
import hashlib
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile

source = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest() == "3e7d013fd579b584835fbb1ba601526146361b01c4af1c911bcf3d1c4ce94dd9"
match = re.search(rb"^pub\(crate\) fn fnv1a64\([^\n]*\n.*?^}", source, re.M | re.S)
assert match is not None
tests = br"""
#[test] fn empty() { assert_eq!(fnv1a64(b""), 0xcbf29ce484222325); }
#[test] fn reference() { assert_eq!(fnv1a64(b"hello"), 0xa430d84680aabd0b); }
#[test] fn exact_bytes() { assert_ne!(fnv1a64(b"word"), fnv1a64(b"word\n")); }
#[test] fn json_key_order_is_not_normalized_here() {
    assert_ne!(fnv1a64(br#"{"a":1,"b":2}"#), fnv1a64(br#"{"b":2,"a":1}"#));
}
"""
with tempfile.TemporaryDirectory() as work:
    src = Path(work) / "primitive.rs"
    out = Path(work) / "primitive"
    src.write_bytes(match.group() + b"\n" + tests)
    env = {"HOME": work, "PATH": "/usr/bin:/bin"}
    subprocess.run([os.environ.get("RUSTC", "rustc"), "--edition=2024", "--test", str(src), "-o", str(out)], check=True, env=env)
    subprocess.run([str(out)], check=True, env=env)
