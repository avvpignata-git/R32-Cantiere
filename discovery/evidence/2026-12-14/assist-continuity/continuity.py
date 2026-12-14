"""Deterministic continuity bank. No model and no writes to the approved text."""
import hashlib
import json
from pathlib import Path
import sys

SLOTS=12
MARKS=(100,200,500)
def wire(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
def h(raw):
    return hashlib.sha256(raw).hexdigest()

def seed(inputs):
    rows={r["id"]:r for r in json.loads(inputs.read_bytes())}
    a,b=rows["R02"],rows["R05"]
    assert a["practice"]==b["practice"]=="SYN-01" and b["previous"]==a["id"]
    assert b["base"]==a["proposal"] and a["closing"]==b["protected_text"]
    return a,b

def generate(a,b,source):
    out=[]
    for i in range(1,501):
        if i==1:
            e={"kind":"start","v":1,"method":a["request"],"work":a["proposal"],"closing":a["closing"]}
        elif i==111:
            e={"kind":"resume","from":1,"v":2,"method":b["request"]}
        elif i==137:
            e={"kind":"evidence","v":2,"source":{"document":"CONTRO-F2","line":2,
                    "digest":h(source),"literal":source.splitlines()[1].decode()}}
        else:
            e={"kind":"draft-note","slot":str(i%SLOTS),"text":f"Nota provvisoria di verifica {i:03d}."}
        out.append({"i":i,**e})
    return out

def apply(state,e):
    if e["i"]!=state["sequence"]+1: raise ValueError("sequenza")
    match e["kind"]:
        case "start":
            if state["sequence"]!=0: raise ValueError("avvio duplicato")
            state.update({k:e[k] for k in ("v","method","work","closing")})
        case "resume":
            if state["v"]!=e["from"] or e["v"]!=state["v"]+1: raise ValueError("revisione")
            state.update(v=e["v"],method=e["method"])
        case "evidence":
            if state["v"]!=e["v"] or state["source"] is not None: raise ValueError("fonte")
            state["source"]=e["source"]
        case "draft-note": state["notes"][e["slot"]]=e["text"]
        case _: raise ValueError("evento")
    state["sequence"]=e["i"]

def replay(rows):
    state={"practice":"SYN-01","sequence":0,"notes":{},"source":None}
    for e in rows: apply(state,e)
    return state

def load_checkpoint(path,expected,source,rev):
    raw=path.read_bytes()
    if h(raw)!=expected: raise ValueError("checkpoint mutato")
    v=json.loads(raw)
    if v["practice"]!="SYN-01" or v["v"]!=rev: raise ValueError("perimetro")
    if v["source"] is not None:
        e=v["source"]
        if e["document"]!="CONTRO-F2" or h(source)!=e["digest"] or source.splitlines()[e["line"]-1].decode()!=e["literal"]:
            raise ValueError("sorgente mutata")
    return v

def compact(state):
    return wire(state)

def tail_projection(history):
    tail=history[-32:]
    # This ablation forgets entries outside the tail; it does not invent a replacement.
    seen={e["kind"]:e for e in tail}
    return {"method":next((seen[k]["method"] for k in ("resume","start") if k in seen),None),
            "source":seen["evidence"]["source"] if "evidence" in seen else None,
            "closing":seen["start"]["closing"] if "start" in seen else None}

if __name__=="__main__":
    path,expected,source,rev,*suffix=sys.argv[1:]
    state=load_checkpoint(Path(path),expected,Path(source).read_bytes(),int(rev))
    if suffix:
        for e in json.loads(Path(suffix[0]).read_bytes()):
            apply(state,e)
    sys.stdout.buffer.write(wire(state))

