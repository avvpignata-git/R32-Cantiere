from contextlib import closing
import hashlib
import json
from pathlib import Path
import signal
import sqlite3
import subprocess
import sys
import tempfile
import unittest

D=Path(__file__).resolve().parent
R05=D.parent/"assist-r02/r05.py"
CASES=Path(sys.argv.pop(1))
LITERAL="La nota reca la data del 12, non quella del 13."
ATTACHMENT=("Registro controparte sintetica\n"+LITERAL+"\n").encode()

def worker(script,*args,crash=False):
    p=subprocess.run([sys.executable,"-IB",str(script),*map(str,args)],
                     text=True,capture_output=True,check=False)
    if crash:
        assert p.returncode==-signal.SIGKILL,(p.returncode,p.stdout,p.stderr)
        assert not p.stdout,p.stdout
        return None
    if p.returncode:
        raise RuntimeError(p.stderr)
    return json.loads(p.stdout)

class Recovery(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        d=Path(self.temp.name)
        self.db,self.sink,self.input,self.attach=(d/n for n in ("local.sqlite","result.sqlite","event.json","contraria.txt"))
        self.attach.write_bytes(ATTACHMENT)
        self.event=dict(event="demo-pec-002",practice="SYN-01",revision=2,document="CONTRO-F2",
                        subject="Deposito inventato",allegation=LITERAL,locator="riga 2",
                        attachment_sha256=hashlib.sha256(ATTACHMENT).hexdigest())
        self.original_input=CASES.read_bytes()
        a=worker(R05,CASES,self.db,"seed","executor-a","SYN-01",1)
        b=worker(R05,CASES,self.db,"advance","executor-b","SYN-01",2)
        self.assertEqual((a["result"],b["result"]),("checkpointed","resumed"))
        self.original_work=self.query(self.db,"SELECT * FROM work")
    def ingest(self,phase="none",crash=False,event=None):
        self.input.write_text(json.dumps(self.event if event is None else event),encoding="utf-8")
        return worker(D/"recover.py","ingest",self.db,self.input,self.attach,phase,crash=crash)
    def drain(self,mode="keyed",phase="none",crash=False):
        return worker(D/"recover.py","drain",self.db,self.sink,mode,phase,crash=crash)
    def query(self,db,query):
        with closing(sqlite3.connect(db)) as c, c:
            return c.execute(query).fetchall()
    def notice(self):
        return self.query(self.db,"SELECT identity,acknowledged FROM notice")
    def visible(self):
        return self.query(self.sink,"SELECT identity,payload FROM visible")
    def tearDown(self):
        self.assertEqual(self.original_work,self.query(self.db,"SELECT * FROM work"))
        self.assertEqual([],self.query(self.db,"SELECT * FROM proposed"))
        self.assertEqual(self.original_input,CASES.read_bytes())
        self.assertEqual(ATTACHMENT,self.attach.read_bytes())

    def test_ingress_kill_before_commit_requires_source_retry(self):
        self.ingest("before-ingress-commit",crash=True)
        self.assertEqual([],self.notice())
        self.assertEqual({"result":"committed"},self.ingest())
        self.assertEqual({"result":"duplicate"},self.ingest())
        self.assertEqual(1,self.drain()["attempts"])
        self.assertEqual(1,len(self.visible()))

    def test_durable_ingress_kill_before_projection(self):
        self.ingest("after-ingress-commit",crash=True)
        self.assertEqual(1,len(self.notice()))
        self.assertFalse(self.sink.exists())
        self.assertEqual({"result":"duplicate"},self.ingest())
        self.assertEqual(1,self.drain()["attempts"])
        self.assertEqual(0,self.drain()["attempts"])
        identity,raw=self.visible()[0]
        self.assertEqual(json.loads(raw),self.event)
        self.assertEqual([(identity,1)],self.notice())

    def test_receiver_kill_before_ack_keyed_sink_visible_once(self):
        self.ingest()
        self.drain(phase="after-receiver-commit",crash=True)
        first=self.visible()
        self.assertEqual(1,len(first))
        self.assertEqual([(first[0][0],0)],self.notice())
        self.assertEqual(1,self.drain()["attempts"])
        self.assertEqual(first,self.visible())
        self.assertEqual([(first[0][0],1)],self.notice())

    def test_same_crash_without_receiver_key_duplicates_visible_effect(self):
        self.ingest()
        self.drain(mode="naive",phase="after-receiver-commit",crash=True)
        self.assertEqual(1,len(self.visible()))
        self.assertEqual(1,self.drain(mode="naive")["attempts"])
        rows=self.visible()
        self.assertEqual(2,len(rows))
        self.assertEqual(rows[0],rows[1])

    def test_unknown_scope_and_conflicting_replay(self):
        for edit in (dict(practice="OTHER"),dict(revision=1)):
            self.assertEqual({"result":"out-of-scope"},self.ingest(event={**self.event,**edit}))
        self.assertEqual([],self.notice())
        self.ingest()
        self.assertEqual({"result":"conflict"},self.ingest(event={**self.event,"subject":"Altra notifica"}))
        self.assertEqual(1,self.drain()["attempts"])
        self.assertEqual(self.event,json.loads(self.visible()[0][1]))

if __name__=="__main__":
    unittest.main(verbosity=2)
