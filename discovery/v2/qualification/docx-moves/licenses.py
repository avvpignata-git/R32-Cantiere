"""Inventory SPDX declarations of the selected Cargo tree, not the entire lock."""
import re,sys,tomllib
from pathlib import Path
w,p,cache=map(Path,sys.argv[1:])
ws=tomllib.loads((w/"Cargo.toml").read_text())["workspace"]["package"]
packages={}
for f in w.glob("crates/*/Cargo.toml"):
    pkg=tomllib.loads(f.read_text())["package"]
    packages[pkg["name"]]=(pkg.get("license",{}),pkg.get("license-file",""),"public git pin")
for name,version in sorted(set(re.findall(r"^([a-zA-Z0-9_-]+) v(\S+)",p.read_text(),re.M))):
    if name in packages:
        lic,licfile,origin=packages[name]
        if isinstance(lic,dict):lic=ws.get("license","")
    else:
        matches=list((cache/"registry/src").glob(f"*/{name}-{version}/Cargo.toml"))
        if not matches: raise FileNotFoundError(f"{name} {version}")
        pkg=tomllib.loads(matches[0].read_text())["package"]
        lic,licfile,origin=pkg.get("license",""),pkg.get("license-file",""),"crates.io"
    print(name,version,lic,licfile,origin,sep="\t")
