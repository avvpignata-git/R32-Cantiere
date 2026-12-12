"""Read-only inventory checks for one synthetic model; not a provider trust claim."""
from http.client import HTTPConnection, HTTPException
import re
from ollama_local_lab import MODEL, LIMIT, invoke, strict_json

DIGEST=re.compile(r"[a-f0-9]{64}",re.ASCII)
FIXTURE_REV="a5"*32  # intentionally fictional; not a real model manifest

def fetch_inventory(port,kind):
    if kind not in ("tags","ps") or type(port) is not int or not 1<=port<=65535:
        return None
    conn=HTTPConnection("127.0.0.1",port,timeout=0.8)
    try:
        conn.request("GET",f"/api/{kind}")
        r=conn.getresponse()
        if r.status!=200 or r.headers.get_content_type()!="application/json":
            return None
        raw=r.read(LIMIT+1)
        if len(raw)>LIMIT:
            return None
        return strict_json(raw)
    except (OSError,HTTPException,ValueError,TypeError,AttributeError,RecursionError):
        return None
    finally:
        conn.close()

def reports_expected(inventory):
    if not isinstance(inventory,dict):
        return False
    rows=inventory.get("models")
    if not isinstance(rows,list) or any(not isinstance(x,dict) for x in rows):
        return False
    hits=[x for x in rows if MODEL in (x.get("name"),x.get("model"))]
    if len(hits)!=1:
        return False
    row=hits[0]
    digest=row.get("digest")
    return (row.get("name")==MODEL and row.get("model")==MODEL and isinstance(digest,str)
            and DIGEST.fullmatch(digest) is not None and digest==FIXTURE_REV)

def run_if_observed(packet,current,port):
    def checked():
        if not reports_expected(fetch_inventory(port,"tags")):
            return None
        if not reports_expected(fetch_inventory(port,"ps")):
            return None
        return current()
    # Existing adapter calls checked before sending and again before accepting.
    return invoke(packet,checked,port)
