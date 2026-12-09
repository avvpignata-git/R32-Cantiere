"""Prepare the pinned WordCraft library's DOCX-only production closure."""
import argparse
import json
import pathlib
import subprocess
import tomllib


p=argparse.ArgumentParser(description=__doc__)
p.add_argument("upstream",type=pathlib.Path)
p.add_argument("out",type=pathlib.Path)
p.add_argument("revision", choices=["4d175476c6d1f5edc677553509cf88e5178de228","e92bc8cbafedc037a54824acfa495bf5a3075a08","ddcbd7bbed5162b0023666c29d06c2b5d0d82a82"])
a=p.parse_args()
PIN=a.revision
def git(*args):
 return subprocess.check_output(["git","-C",a.upstream,*args])
if git("rev-parse",PIN+"^{commit}").decode().strip()!=PIN:
 raise ValueError("unexpected source revision")
def render(v):
 if isinstance(v,dict):return "{"+", ".join(f"{json.dumps(k)} = {render(x)}" for k,x in v.items())+"}"
 if isinstance(v,list):return "["+", ".join(render(x) for x in v)+"]"
 return json.dumps(v)
root=tomllib.loads(git("show",PIN+":Cargo.toml").decode())
deps=root["workspace"]["dependencies"]
a.out.mkdir(parents=True,exist_ok=False)
(a.out/"Cargo.lock").write_bytes(git("show",PIN+":Cargo.lock"))
todo=["crates/docx"];seen=set();inherited=set()
while todo:
 base=todo.pop()
 if base in seen:continue
 seen.add(base)
 prefix=base+'/'
 raw=git("show",PIN+":"+prefix+"Cargo.toml").decode()
 # Keep production tables/feature declarations. The nine audited dev tables are last.
 raw=raw.split("[dev-dependencies]",1)[0]
 manifest=tomllib.loads(raw)
 if "build" in manifest["package"] or "build-dependencies" in manifest:
    raise ValueError("unexpected build script")
 paths=git("ls-tree","-r","--name-only",PIN,"--",prefix).decode().splitlines()
 if prefix+"build.rs" in paths:raise ValueError("unexpected build.rs")
 for path in paths:
    rel=path.removeprefix(prefix)
    if rel!="README.md" and not rel.startswith("src/"):continue
    dest=a.out/path;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(git("show",PIN+":"+path))
 (a.out/base/"Cargo.toml").write_text(raw)
 groups=[manifest,*manifest.get("target",{}).values()]
 for group in groups:
    for name,value in group.get("dependencies",{}).items():
        if isinstance(value,dict) and value.get("workspace"):
            inherited.add(name)
            dep=deps[name]
            if isinstance(dep,dict) and "path" in dep:todo.append(dep["path"])
package=root["workspace"]["package"]
data=["[workspace]",'resolver = "3"',"members = "+render(sorted(seen)),"[workspace.package]"]
data.extend(f"{k} = {render(v)}" for k,v in package.items())
data.append("[workspace.dependencies]")
data.extend(f"{json.dumps(k)} = {render(deps[k])}" for k in sorted(inherited))
data.append("[workspace.lints.rust]")
(a.out/"Cargo.toml").write_text("\n".join(data)+"\n")
for name in ["LICENSE-MIT", "LICENSE-APACHE", "NOTICE"]:
 (a.out/name).write_bytes(git("show",PIN+":"+name))
