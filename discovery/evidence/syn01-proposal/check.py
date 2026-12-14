from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import unittest

D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/"2026-12-14/c4-recovery"))
import verify as c4
from recover import init_outbox

class Review(unittest.TestCase):
    def setUp(self):
        self.lab=c4.Recovery()
        self.addCleanup(self.lab.doCleanups)
        self.lab.setUp()
        self.addCleanup(self.unchanged)
        with closing(sqlite3.connect(self.lab.db)) as c,c:
            init_outbox(c)
        proposal=c4.worker(c4.R05,c4.CASES,self.lab.db,"propose","executor-b","SYN-01",2)
        self.assertEqual(proposal["result"],"proposed")
        self.before=proposal["original_closing"]
        self.after=proposal["proposal"]

    def unchanged(self):
        self.assertEqual(self.lab.original_work,self.lab.query(self.lab.db,"SELECT * FROM work"))
        self.assertEqual(self.lab.original_input,c4.CASES.read_bytes())
        self.assertEqual(c4.ATTACHMENT,self.lab.attach.read_bytes())

    def call(self,revision=2,good=True):
        p=subprocess.run([sys.executable,"-IB",str(D/"preview.py"),str(self.lab.db),
            str(self.lab.sink),str(self.lab.attach),str(c4.CASES),"SYN-01",str(revision)],
            text=True,capture_output=True)
        if not good:
            self.assertTrue(p.returncode and not p.stdout)
            return
        self.assertEqual(p.returncode,0,p.stderr)
        view=json.loads(p.stdout)
        self.assertEqual(view["diff"],{"removed":self.before,"inserted":self.after})
        self.assertEqual(view["section"],"conclusioni")
        self.assertFalse(view["applied"])
        self.assertFalse(view["date_established"])
        return view

    def test_hypothesis_without_counter_is_not_a_fact(self):
        view=self.call()
        self.assertEqual(view["status"],"proposal-only")
        self.assertIsNone(view["counter_evidence"])

    def test_durable_counter_pending_pauses_review(self):
        self.lab.ingest("after-ingress-commit",crash=True)
        self.assertEqual(self.call()["status"],"held-pending-source")
        self.assertFalse(self.lab.sink.exists())

    def test_dissent_next_to_same_diff_and_no_application_after_replay(self):
        self.lab.ingest()
        self.lab.drain(phase="after-receiver-commit",crash=True)
        view=self.call()
        self.assertEqual(view["status"],"held-contrary-source")
        ev=view["counter_evidence"]
        self.assertEqual((ev["locator"],ev["quote"],ev["sha256"]),("riga 2",c4.LITERAL,self.lab.event["attachment_sha256"]))
        self.assertEqual(ev["document"],"CONTRO-F2")
        self.lab.drain()
        self.assertEqual(self.call(),view)
        self.assertEqual(len(self.lab.visible()),1)
        self.assertEqual(len(self.lab.query(self.lab.db,"SELECT * FROM proposed")),1)

    def test_stale_revision_or_changed_conclusion_or_source_is_rejected(self):
        self.call(1,good=False)
        with closing(sqlite3.connect(self.lab.db)) as c:
            with c: c.execute("UPDATE work SET closing='mutated'")
            try: self.call(good=False)
            finally:
                with c: c.execute("UPDATE work SET closing=?",(self.before,))
        self.lab.ingest()
        self.lab.drain()
        source=self.lab.attach.read_bytes()
        try:
            self.lab.attach.write_bytes(source.replace(b"Registro",b"Allegato",1))
            self.call(good=False)
        finally: self.lab.attach.write_bytes(source)

if __name__=="__main__":
    unittest.main(verbosity=2)
