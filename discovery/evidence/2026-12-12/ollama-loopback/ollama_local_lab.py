"""Loopback-only text adapter for the synthetic R33 qualification. No tools."""
from dataclasses import dataclass
from http.client import HTTPConnection, HTTPException
import hashlib
import json

LIMIT=16384
MODEL="r33-fixture-local"
KINDS=("studio_rules","specialist_skills","practice_area_rules","project_overview",
       "issue","evidence_refs","current_task")

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:
            raise ValueError("duplicate key")
        out[k]=v
    return out

def strict_json(data):
    def nonfinite(_):
        raise ValueError("nonfinite")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique, parse_constant=nonfinite)

@dataclass(frozen=True)
class Scope:
    project:str
    revision:str
    digest:str

def scope_of(packet):
    if not 0 < len(packet) <= 8192:
        raise ValueError("packet length")
    body=strict_json(packet)
    if body["schema"]!="r33-lab-1" or body["project"]!="demo-a":
        raise ValueError("not a synthetic packet")
    layers=body["layers"]
    if tuple(x["kind"] for x in layers)!=KINDS:
        raise ValueError("missing context")
    rev=layers[-1]["revision"]
    if not isinstance(rev,str) or not rev:
        raise ValueError("revision")
    for x in layers[3:]:
        if (x["scope"],x["revision"])!=(body["project"],rev):
            raise ValueError("scope")
    return Scope(body["project"],rev,sha(packet))

def invoke(packet:bytes, current, port:int):
    conn=None
    try:
        scope=scope_of(packet)
        if current()!=scope or type(port) is not int or not 1<=port<=65535:
            return None
        req=json.dumps({"model":MODEL,"stream":False,"messages":[
          {"role":"user","content":packet.decode("utf-8")} ]},ensure_ascii=False).encode("utf-8")
        if len(req)>LIMIT:
            return None
        # The numeric destination is fixed. HTTPConnection has no proxy/redirect support.
        conn=HTTPConnection("127.0.0.1",port,timeout=0.8)
        conn.request("POST","/api/chat",body=req,headers={"Content-Type":"application/json"})
        res=conn.getresponse()
        if res.status!=200 or res.headers.get_content_type()!="application/json":
            return None
        raw=res.read(LIMIT+1)
        if len(raw)>LIMIT:
            return None
        doc=strict_json(raw)
        if doc.get("model")!=MODEL or doc.get("done") is not True or doc.get("done_reason")!="stop":
            return None
        msg=doc["message"]
        if msg.get("role")!="assistant" or any(k in msg for k in ("tool_calls","images","function_call")):
            return None
        content=msg["content"]
        if not isinstance(content,str) or not content.strip() or current()!=scope:
            return None
        return content
    except (OSError,HTTPException,ValueError,TypeError,KeyError,AttributeError,RecursionError):
        return None
    finally:
        if conn:
            conn.close()
