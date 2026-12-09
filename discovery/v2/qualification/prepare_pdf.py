"""Reproduce the audited read-only slice of craft-pdf and its vendored parser."""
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
(a.out/"Cargo.lock").write_bytes(git("show",rev+":Cargo.lock"))
for prefix in ("crates/pdf/","vendor/hayro-syntax/","vendor/hayro-jbig2/"):
 paths=git("ls-tree","-r","--name-only",rev,"--",prefix).decode().splitlines()
 for path in paths:
    rel=path.removeprefix(prefix)
    if not rel.startswith("src/") and rel not in ("Cargo.toml","README.md","LICENSE-MIT","LICENSE-APACHE","SOURCE.json"):continue
    dest=a.out/path;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(git("show",rev+":"+path))
(a.out/"Cargo.toml").write_text("""
[workspace]
resolver = "3"
members = ["crates/pdf"]
exclude = ["vendor/hayro-syntax","vendor/hayro-jbig2"]
[patch.crates-io]
hayro-syntax = { path = "vendor/hayro-syntax" }
""")
# Reproduce production read dependencies; intentionally exclude all unrelated features and dev tests.
(a.out/"crates/pdf/Cargo.toml").write_text("""
[package]
name = "craft-pdf"
version = "0.1.0"
edition = "2024"
rust-version = "1.95"
license = "MIT OR Apache-2.0"
[features]
default = []
read = ["dep:hayro-syntax","dep:thiserror"]
[dependencies]
hayro-syntax = { version = "=0.7.2", default-features = false, features = ["std"], optional = true }
thiserror = { version = "2", optional = true }
serde = { version = "1", features = ["derive"] }
""")
tests=a.out/"crates/pdf/tests";tests.mkdir()
shutil.copyfile(pathlib.Path(__file__).with_name("pdf.rs"),tests/"t16_pdf.rs")
pdf=bytearray(b"%PDF-1.4\n")
offs=[]
for n,obj in enumerate((b"<< /Type /Catalog /Pages 2 0 R >>",b"<< /Type /Pages /Count 1 /Kids [3 0 R] >>",b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 300] >>"),1):
 offs.append(len(pdf));pdf+=f"{n} 0 obj\n".encode()+obj+b"\nendobj\n"
start=len(pdf)
pdf+=b"xref\n0 4\n0000000000 65535 f \n"
for off in offs:pdf+=f"{off:010d} 00000 n \n".encode()
pdf+=f"trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
(tests/"synthetic.pdf").write_bytes(pdf)
