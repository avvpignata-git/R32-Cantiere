"""Extract audited crate source paths from immutable local Git worktrees. Never runs source."""
import argparse
import pathlib
import shutil
import subprocess
import tomllib

SOURCES={
 "craft-libs":("32764922248316a8888aa68721cda80c368d505b",("atomic","sniff","jsonc")),
 "craft-anything":("214a5491f50eb2a5af3cb026bff88ed71fb0d979",("evidence",)),
}
q=lambda s:'"'+s+'"'

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("upstreams",type=pathlib.Path)
 p.add_argument("output",type=pathlib.Path)
 a=p.parse_args()
 for source,(revision,crates) in SOURCES.items():
    repo=a.upstreams.resolve()/source
    def git(*args):
        return subprocess.check_output(["git","-C",repo,*args])
    if git("rev-parse","HEAD").decode().strip()!=revision:
        raise ValueError(f"{source}: source revision mismatch")
    d=a.output.resolve()/source
    d.mkdir(parents=True,exist_ok=False)
    root=tomllib.loads(git("show",revision+":Cargo.toml").decode())
    package=root["workspace"]["package"]
    lines=['[workspace]','resolver = "3"','members = ['+", ".join(q(n) for n in crates)+']','[workspace.package]']
    lines.extend(f'{k} = {q(package[k])}' for k in ("edition","version","license","rust-version","repository"))
    lines.append('[workspace.dependencies]')
    # These are precisely the direct inherited registry declarations used by these crates.
    dependencies=("serde_json",) if source=="craft-libs" else ("serde","serde_json","sha2","hex","thiserror")
    for dep in dependencies:
        v=root["workspace"]["dependencies"][dep]
        if isinstance(v,str):
            lines.append(f'{dep} = {q(v)}')
        else:
            assert set(v)=={"version","features"}
            lines.append(f'{dep} = {{ version = {q(v["version"])}, features = [{", ".join(q(f) for f in v["features"])}] }}')
    lines+=['[workspace.lints.rust]']
    (d/'Cargo.toml').write_text('\n'.join(lines)+'\n')
    (d/'Cargo.lock').write_bytes(git("show",revision+":Cargo.lock"))
    for name in crates:
        prefix=f'crates/{name}/'
        for path in git("ls-tree","-r","--name-only",revision,"--",prefix).decode().splitlines():
            rel=path.removeprefix(prefix)
            if rel!="Cargo.toml" and not rel.startswith(("src/","tests/")):
                continue
            if ".." in pathlib.PurePosixPath(rel).parts or rel=="build.rs":
                raise ValueError("Unexpected source path")
            out=d/name/rel
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_bytes(git("show",revision+":"+path))
        m=tomllib.loads((d/name/'Cargo.toml').read_text())
        if "build" in m["package"] or "build-dependencies" in m:
            raise ValueError("Unexpected upstream build script")
        custom=pathlib.Path(__file__).with_name(name+'.rs')
        test=d/name/'tests'/'t16_differential.rs'
        test.parent.mkdir(exist_ok=True)
        if name=="atomic":
            # Upstream disables automatic integration tests; register this fixture explicitly.
            with (d/name/'Cargo.toml').open('a') as f:
                f.write('\n[[test]]\nname="t16_differential"\npath="tests/t16_differential.rs"\n')
        shutil.copyfile(custom,test)

if __name__=="__main__":
 main()
