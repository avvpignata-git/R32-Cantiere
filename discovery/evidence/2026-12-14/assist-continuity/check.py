import ast
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from continuity import MARKS, compact, generate, h, replay, seed, tail_projection, wire

_, input_file,c4_file=sys.argv
a,b=seed(Path(input_file))
tree=ast.parse(Path(c4_file).read_bytes())
literal,=tuple(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
       and any(isinstance(t,ast.Name) and t.id=="LITERAL" for t in n.targets))
source=("Registro controparte sintetica\n"+literal+"\n").encode()
history=generate(a,b,source)
assert len({(e["slot"],e["text"]) for e in history if e["kind"]=="draft-note"})==497

def worker(cp,proof,source_file,rev,suffix=None,ok=True):
    args=[sys.executable,"-IB",str(Path(__file__).with_name("continuity.py")),str(cp),proof,str(source_file),str(rev)]
    if suffix is not None: args.append(str(suffix))
    p=subprocess.run(args,capture_output=True,check=False)
    if ok:
        assert p.returncode==0,p.stderr
        return p.stdout
    assert p.returncode!=0 and not p.stdout
    return None

print("eventi\tregistro_byte\tcheckpoint_byte\triduzione_pct\tprescrizione\tfonte\tchiusura\tcoda32_perde")
with tempfile.TemporaryDirectory() as td:
    d=Path(td)
    cp=d/"state.json"
    src=d/"contraria.txt"
    suffix=d/"suffix.json"
    src.write_bytes(source)
    previous=None
    for mark in MARKS:
        prefix=history[:mark]
        full=replay(prefix)
        data=compact(full)
        if previous is not None:
            begin,prev_hash,prev_rev=previous
            suffix.write_bytes(wire(history[begin:mark]))
            assert worker(cp,prev_hash,src,prev_rev,suffix)==data
        cp.write_bytes(data)
        proof=h(data)
        assert worker(cp,proof,src,full["v"])==data
        assert full["closing"]==a["closing"]==b["protected_text"]
        assert full["method"]==(a["request"] if mark==100 else b["request"])
        assert (full["source"] is None if mark==100 else
            full["source"]=={"document":"CONTRO-F2","line":2,"digest":h(source),"literal":literal})
        assert set(full["notes"])==set(map(str,range(12)))
        discarded=tail_projection(prefix)
        lost=[name for name in discarded if discarded[name]!=full[name]]
        assert lost==(["method","closing"] if mark==100 else ["method","source","closing"])
        full_bytes=len(wire(prefix))
        print(mark,full_bytes,len(data),f"{100*(1-len(data)/full_bytes):.1f}",
            f"r{full['v']}",("assente" if mark==100 else "CONTRO-F2:2"),
            "intatta",",".join(lost),sep="\t")
        # Expected checkpoint digest comes from the full replay, not from the resumed worker.
        for key in ["method","closing","source"]:
            changed=dict(full)
            changed[key]="alterato"
            cp.write_bytes(wire(changed))
            worker(cp,proof,src,full["v"],ok=False)
        cp.write_bytes(data)
        worker(cp,proof,src,9,ok=False)
        if mark!=100:
            src.write_bytes(source.replace(b"Registro",b"Allegato",1))
            worker(cp,proof,src,full["v"],ok=False)
            src.write_bytes(source)
        previous=mark,proof,full["v"]
