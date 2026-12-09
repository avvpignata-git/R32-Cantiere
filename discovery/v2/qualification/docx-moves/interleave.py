"""Measure four independently built executables in balanced serial order."""
import argparse,json,os,re,statistics,subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("fixtures",type=Path)
p.add_argument("out",type=Path)
p.add_argument("binaries",nargs="+",help="variant=path, distinct target directory for each variant")
p.add_argument("--rounds",type=int,default=8)
a=p.parse_args()
binary={v:Path(path).resolve(strict=True) for v,path in [s.split("=",1) for s in a.binaries]}
names=list(binary)
assert len(names)>1 and a.rounds>0 and a.rounds%(2*len(names))==0
assert len(set(binary.values()))==len(names)
out=a.out.resolve(); out.mkdir(parents=True,exist_ok=True)
rows=[]
for i in range(a.rounds):
    j=i%len(names)
    order=names[j:]+names[:j]
    if (i//len(names))%2: order.reverse()
    for pos,v in enumerate(order):
        work=out/v
        work.mkdir(exist_ok=True)
        env={"PATH":"/usr/bin:/bin","HOME":str(work),"TMPDIR":str(work),"FIXTURES":str(a.fixtures.resolve()),"OUTPUT":str(work),"T16_BATCHES":"1"}
        s=subprocess.run([binary[v],"--nocapture"],env=env,check=True,capture_output=True,text=True).stdout
        n,ns=re.findall(r"^roundtrip_n=(\d+) wall_ns=(\d+)$",s,re.M)[0]
        rows.append(dict(round=i,position=pos,variant=v,operations=int(n),ns=int(ns)))
summary={v:statistics.median(r["ns"]/r["operations"]/1e6 for r in rows if r["variant"]==v) for v in names}
print(json.dumps({"median_ms":summary,"raw":rows},indent=2))
