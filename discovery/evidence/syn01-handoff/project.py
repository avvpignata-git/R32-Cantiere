"""Read the actual laboratory C4 sink. No dispatch, source write or proposal."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys

BASE=Path(__file__).resolve().parent
LAB=BASE.parent
sys.path.insert(0,str(LAB/"2026-12-14/c4-recovery"))
from recover import validate, wire, digest, PRACTICE, TASK, NEW
sys.path.insert(0,str(LAB/"2026-12-13/rune-a-panel/bridge/d-views"))
from projection import render_wire

def connect(path):
    return sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)

def read(work,sink,source,practice,revision,notice_id,cursor):
    if (practice,revision)!=(PRACTICE,2) or cursor!="controllo-fonte":
        raise ValueError("incarico o cursore estraneo")
    with closing(connect(work)) as db:
        db.execute("BEGIN")
        state=db.execute("SELECT practice,revision,method,closing FROM work WHERE task=?",(TASK,)).fetchall()
        notices=db.execute("SELECT identity,payload FROM notice WHERE event=? AND practice=? AND revision=?",(notice_id,practice,revision)).fetchall()
    if len(state)!=1 or state[0][:3]!=(practice,revision,digest(NEW)) or len(notices)!=1:
        raise ValueError("stato o pendenza non univoci")
    if not sink.exists():
        return None
    identity,body=notices[0]
    with closing(connect(sink)) as db:
        shown=db.execute("SELECT payload FROM visible WHERE identity=?",(identity,)).fetchall()
    if shown!=[(body,)] or identity!=digest(body):
        raise ValueError("avviso assente, difforme o duplicato")
    e=json.loads(body)
    if (e.get("practice"),e.get("revision"),e.get("event"),e.get("document"))!=(practice,revision,notice_id,"CONTRO-F2"):
        raise ValueError("avviso estraneo")
    with source.open("rb") as f:
        evidence=f.read(16385)
    validate(e,evidence)
    return {
        "pending":identity,"practice":practice,"task":TASK,"revision":revision,"cursor":cursor,
        "document":e["document"],"sha256":e["attachment_sha256"],"locator":e["locator"],
        "quote":evidence.splitlines()[1].decode("utf-8"),
        "method_sha256":state[0][2],"closing_sha256":digest(state[0][3]),
    }

if __name__=="__main__":
    work,sink,source,practice,revision,notice,cursor,kind=sys.argv[1:]
    value=read(Path(work),Path(sink),Path(source),practice,int(revision),notice,cursor)
    print(wire(None if value is None else render_wire(kind,value)))

