from pathlib import Path
import json
import tomllib

def registry(path):
    return {(r["name"], r["version"], r["source"], r["checksum"])
            for r in tomllib.loads(Path(path).read_text())["package"]
            if r.get("source","").startswith("registry+")}

a,b=registry("Cargo.lock"),registry("upstream.lock")
assert a <= b, sorted(a-b)
print(f"REGISTRY_PINS\t{len(a)} of {len(a)} match upstream versions and checksums")

rows=[line.split("\t") for line in Path("rust.tsv").read_text().splitlines()]
for page in ("1","2"):
    upstream=[line for line in Path(f"page-{page}.txt").read_text().splitlines() if line.strip()]
    rust=[r[2] for r in rows if r[:2]==["TEXT",page]]
    assert upstream == rust, (page,upstream,rust)
    assert len([r for r in rows if r[:2]==["SPAN",page]])==1
    print(f"ORACLE\tpage {page}\t{len(rust)} exact non-empty lines")
raw=json.loads(Path("metadata.json").read_text())
resolved={r["id"] for r in raw["resolve"]["nodes"]}
for row in sorted((p["name"],p["version"],p.get("license")) for p in raw["packages"] if p["id"] in resolved):
    print("MANIFEST_LICENSE\t"+"\t".join(x or "UNDECLARED" for x in row))
