"""Reduced workspace for default MIME/codepage with synthetic input only."""
import argparse
import pathlib
import shutil
import subprocess
from prepare import SOURCES

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("upstream",type=pathlib.Path)
p.add_argument("out",type=pathlib.Path)
a=p.parse_args()
rev=SOURCES["craft-libs"][0]
def git(*args):
 return subprocess.check_output(["git","-C",a.upstream,*args])
if git("rev-parse","HEAD").decode().strip()!=rev:
 raise ValueError("unexpected source revision")
a.out.mkdir(parents=True,exist_ok=False)
(a.out/"Cargo.toml").write_text("""
[workspace]
resolver = "3"
members = ["crates/mime","crates/codepage"]
[workspace.package]
version = "0.1.0"
edition = "2024"
license = "MIT OR Apache-2.0"
rust-version = "1.95"
repository = "https://github.com/storytold/craft-libs"
[workspace.dependencies]
craft-codepage = { path = "crates/codepage" }
encoding_rs = "0.8"
chrono = { version = "0.4.45", default-features = false, features = ["std"] }
[workspace.lints.rust]
""")
(a.out/"Cargo.lock").write_bytes(git("show",rev+":Cargo.lock"))
for crate in ("mime","codepage"):
 base=f"crates/{crate}/"
 for path in git("ls-tree","-r","--name-only",rev,"--",base).decode().splitlines():
    rel=path.removeprefix(base)
    if rel!="Cargo.toml" and not rel.startswith("src/"):
        continue
    dest=a.out/path
    dest.parent.mkdir(parents=True,exist_ok=True)
    data=git("show",rev+":"+path)
    if rel=="Cargo.toml":
        # At these audited revisions the dev table is last; no upstream tests are run.
        data=data.split(b"[dev-dependencies]",1)[0]
    dest.write_bytes(data)
tests=a.out/"crates/mime/tests"
tests.mkdir()
for name in ("mime.rs","synthetic.eml"):
 shutil.copyfile(pathlib.Path(__file__).with_name(name),tests/name)
