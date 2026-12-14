"""A read-only projection of the N1 specimen; not a Google client."""
import copy
import hashlib
import json
from pathlib import Path
import re
import sys

def h(raw):
    return hashlib.sha256(raw).hexdigest()

def canonical(data):
    return json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()

def reject(condition, label):
    if condition:
        raise ValueError(label)

def project(raw, receipt, current):
    reject(not receipt.get("revision") or receipt["revision"]!=current.get("before")
           or current["before"]!=current.get("after"),"revision")
    reject(h(raw)!=receipt["markdown_sha256"],"export")
    before=current.get("comment_before")
    after=current.get("comment_after")
    reject(not before or not after or before!=after
           or h(canonical(before))!=receipt["comment_sha256"],"comment")
    s=raw.decode()
    markers=re.findall(r"^([^\n]+?)\[\^([0-9]+)\][ \t]*$",s,re.M)
    notes=re.findall(r"^\[\^([0-9]+)\]:[ \t]*(\S[^\n]*)$",s,re.M)
    reject(len(markers)!=1 or len(notes)!=1 or markers[0][1]!=notes[0][0],"footnote")
    body,nid=markers[0]
    note=notes[0][1]
    excerpt=before.get("quote")
    reject(not excerpt or excerpt!=body or s.count(excerpt)!=1 or not before.get("content")
           or before.get("anchorPresent") is not False,"comment-reference")
    return [
        {"id":"B1","kind":"body","literal":body},
        {"id":"N1","kind":"footnote","literal":note,"reference":{"kind":"markdown-note","id":nid,"from":"B1"}},
        {"id":"C1","kind":"review-comment","literal":before["content"],"reference":{
            "kind":"quoted-text","literal":excerpt,"native_position":None}},
    ]

def scaffold(md, ref):
    # For offline reproduction only. The live comparison run supplies the separately observed pair.
    names=re.split(r"^## .*\[(B1|N1|C1)\]\n",ref,flags=re.M)
    expected={k:v.strip() for k,v in zip(names[1::2],names[2::2])}
    comment={"content":expected["C1"],"quote":expected["B1"],"anchorPresent":False}
    return expected,{"before":"synthetic-observation","after":"synthetic-observation",
                       "comment_before":comment,"comment_after":dict(comment)}

def seal(raw,current):
    return {"revision":current["before"],"markdown_sha256":h(raw),
            "comment_sha256":h(canonical(current["comment_before"]))}

def selfcheck(raw, ref, observed):
    expected,fixture=scaffold(raw,ref)
    current=observed if observed is not None else fixture
    receipt=seal(raw,current)
    result=project(raw,receipt,current)
    assert {r["id"]:r["literal"] for r in result}==expected
    assert result[1]["reference"]["from"]=="B1"
    assert result[2]["reference"]["native_position"] is None
    print("B1/body, N1/footnote, C1/review-comment: 3/3 exact")
    print("C1: quoted-text only; native-position absent")
    inputs=[]
    inputs.append(("changed-export",raw+b"\n",receipt,current,"export"))
    for key in ["before","after"]:
        altered={**current,key:"unequal-revision"}
        inputs.append(("revision-"+key,raw,receipt,altered,"revision"))
    altered=copy.deepcopy(current)
    altered["comment_after"]["content"]+=" edit"
    inputs.append(("changed-comment-during-read",raw,receipt,altered,"comment"))
    altered2=copy.deepcopy(current)
    altered2["comment_before"]["content"]+=" edit"
    altered2["comment_after"]["content"]+=" edit"
    inputs.append(("changed-comment-after-receipt",raw,receipt,altered2,"comment"))
    inputs.append(("missing-comment",raw,receipt,{**current,"comment_before":None},"comment"))
    altered_raw=b"\n".join(line for line in raw.split(b"\n") if not line.startswith(b"[^"))
    inputs.append(("missing-note",altered_raw,seal(altered_raw,current),current,"footnote"))
    dup=raw+b"\n"+expected["B1"].encode()+b"\n"
    inputs.append(("ambiguous-excerpt",dup,seal(dup,current),current,"comment-reference"))
    for name,payload,seal_for_case,pair,why in inputs:
        try: project(payload,seal_for_case,pair)
        except ValueError as err: assert str(err)==why,(name,err)
        else: raise AssertionError(name)
        print(name+": refused")

if __name__=="__main__":
    md,ref,*metadata=sys.argv[1:]
    selfcheck(Path(md).read_bytes(),Path(ref).read_text(),
              json.loads(Path(metadata[0]).read_bytes()) if metadata else None)
