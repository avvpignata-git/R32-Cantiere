"""An explicitly unapproved difference for one synthetic R05 case."""
from contextlib import closing
from pathlib import Path
import sys
import json

D=Path(__file__).resolve().parent
LAB=D.parent
sys.path.insert(0,str(LAB/"syn01-handoff"))
from project import connect, read
sys.path.insert(0,str(LAB/"2026-12-14/assist-r02"))
from r05 import TASK,PRACTICE,NEW,cases,digest

def preview(db,sink,source,inputs,practice,revision):
    if (practice,revision)!=(PRACTICE,2):
        raise ValueError("ambito della proposta")
    a,b=cases(inputs)
    with closing(connect(db)) as c:
        c.execute("BEGIN")
        state=c.execute("SELECT practice,revision,method,motivation,closing FROM work WHERE task=?",(TASK,)).fetchall()
        proposal=c.execute("SELECT revision,text FROM proposed WHERE task=?",(TASK,)).fetchall()
        notices=c.execute("SELECT event FROM notice WHERE practice=? AND revision=?",(practice,revision)).fetchall()
    if state!=[(practice,revision,digest(NEW),b["base"],b["protected_text"])] or proposal!=[(revision,b["closing"])]:
        raise ValueError("base, conclusioni o proposta cambiate")
    before=b["protected_text"]
    after=proposal[0][1]
    if before.count("12")!=1 or before.replace("12","13",1)!=after or before==after:
        raise ValueError("differenza eccede l'incarico")
    common={"practice":practice,"task":TASK,"revision":revision,"method_sha256":digest(NEW),
            "section":"conclusioni","basis_sha256":digest(before),
            "diff":{"removed":before,"inserted":after},"applied":False,
            "date_established":False}
    if not notices:
        if sink.exists():
            raise ValueError("ricevente non riconciliato")
        return {**common,"status":"proposal-only","counter_evidence":None}
    if len(notices)!=1 or notices[0][0]!="demo-pec-002":
        raise ValueError("avvisi non univoci")
    shown=read(db,sink,source,practice,revision,notices[0][0],"controllo-fonte")
    if shown is None:
        return {**common,"status":"held-pending-source","counter_evidence":None}
    if (shown["closing_sha256"]!=common["basis_sha256"] or
        shown["method_sha256"]!=common["method_sha256"]):
        raise ValueError("raccordo incompatibile")
    return {**common,"status":"held-contrary-source","counter_evidence":{
        k:shown[k] for k in ("document","locator","quote","sha256","pending")}}

if __name__=="__main__":
    db,sink,source,inputs,practice,revision=sys.argv[1:]
    out=preview(Path(db),Path(sink),Path(source),Path(inputs),practice,int(revision))
    print(json.dumps(out,ensure_ascii=False,sort_keys=True))

