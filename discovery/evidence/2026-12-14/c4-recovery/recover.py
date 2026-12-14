"""Synthetic C4: crash boundaries for local state, not an external PEC connector."""
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import signal
import sqlite3
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "assist-r02"))
from r05 import PRACTICE, TASK, NEW, digest

def die_if(where, phase):
    if where == phase:
        os.kill(os.getpid(), signal.SIGKILL)

def wire(d):
    return json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(",",":"))

def init_outbox(c):
    c.execute("""CREATE TABLE IF NOT EXISTS notice (
        event TEXT NOT NULL, practice TEXT NOT NULL, revision INTEGER NOT NULL,
        identity TEXT NOT NULL, payload TEXT NOT NULL, acknowledged INTEGER NOT NULL DEFAULT 0,
        PRIMARY KEY(practice,revision,event), UNIQUE(identity))""")

def validate(e, evidence):
    fields={"event","practice","revision","document","subject","allegation","locator","attachment_sha256"}
    if (not isinstance(e,dict) or set(e)!=fields
        or type(e["revision"]) is not int
        or any(type(v) is not str or not v for k,v in e.items() if k!="revision")
        or e["locator"]!="riga 2" or len(evidence)>16384
        or len(evidence.splitlines())<2 or e["allegation"].encode()!=evidence.splitlines()[1]
        or hashlib.sha256(evidence).hexdigest()!=e["attachment_sha256"]):
        raise ValueError("invalid synthetic envelope")

def ingest(db,e,evidence,phase):
    validate(e,evidence)
    key=(e["practice"],e["revision"],e["event"])
    body=wire(e)
    identity=digest(body)
    with closing(sqlite3.connect(db,isolation_level="IMMEDIATE")) as c, c:
        init_outbox(c)
        c.execute("BEGIN IMMEDIATE")
        row=c.execute("SELECT practice,revision,method FROM work WHERE task=?",(TASK,)).fetchone()
        if row != (e["practice"],e["revision"],digest(NEW)) or e["practice"]!=PRACTICE:
            return {"result":"out-of-scope"}
        previous=c.execute("SELECT identity FROM notice WHERE practice=? AND revision=? AND event=?",key).fetchone()
        if previous:
            return {"result":"duplicate" if previous==(identity,) else "conflict"}
        c.execute("INSERT INTO notice(event,practice,revision,identity,payload) VALUES(?,?,?,?,?)",
                  (e["event"],e["practice"],e["revision"],identity,body))
        die_if(phase,"before-ingress-commit")
    die_if(phase,"after-ingress-commit")
    return {"result":"committed"}

def drain(db,receiver,mode,phase):
    if mode not in {"keyed","naive"}:
        raise ValueError("unknown laboratory sink")
    with closing(sqlite3.connect(db)) as c, c:
        init_outbox(c)
        items=c.execute("SELECT identity,payload FROM notice WHERE acknowledged=0 ORDER BY identity").fetchall()
    for identity,body in items:
        with closing(sqlite3.connect(receiver,isolation_level="IMMEDIATE")) as sink, sink:
            sink.execute("CREATE TABLE IF NOT EXISTS visible (identity TEXT NOT NULL,payload TEXT NOT NULL)")
            if mode=="keyed":
                sink.execute("CREATE UNIQUE INDEX IF NOT EXISTS visible_identity ON visible(identity)")
                sink.execute("INSERT INTO visible VALUES(?,?) ON CONFLICT(identity) DO NOTHING",(identity,body))
            else:
                sink.execute("INSERT INTO visible VALUES(?,?)",(identity,body))
        die_if(phase,"after-receiver-commit")
        with closing(sqlite3.connect(db,isolation_level="IMMEDIATE")) as c, c:
            c.execute("UPDATE notice SET acknowledged=1 WHERE identity=?",(identity,))
    return {"result":"drained","attempts":len(items)}

if __name__=="__main__":
    op,db,*args=sys.argv[1:]
    if op=="ingest":
        payload,sz,phase=args
        # The runner supplies only these synthetic files; this is not a mail parser.
        e=json.loads(Path(payload).read_bytes())
        result=ingest(db,e,Path(sz).read_bytes(),phase)
    elif op=="drain":
        result=drain(db,*args)
    else:
        raise ValueError("unknown laboratory operation")
    print(wire(result))
