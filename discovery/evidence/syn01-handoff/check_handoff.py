import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import unittest

D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/"2026-12-14/c4-recovery"))
# Original C4 module consumes argv[1] for the isolated public input. No judge files.
import verify as c4

class Panel(unittest.TestCase):
    def setUp(self):
        self.lab=c4.Recovery()
        self.addCleanup(self.lab.doCleanups)
        self.lab.setUp()
        self.addCleanup(self.lab.tearDown)
        self.lab.ingest("after-ingress-commit",crash=True)

    def call(self,kind="fixed",practice="SYN-01",revision=2,good=True):
        p=subprocess.run([sys.executable,"-IB",str(D/"project.py"),str(self.lab.db),
            str(self.lab.sink),str(self.lab.attach),practice,str(revision),
            self.lab.event["event"],"controllo-fonte",kind],text=True,capture_output=True)
        if not good:
            self.assertNotEqual(p.returncode,0)
            self.assertEqual(p.stdout,"")
            return None
        self.assertEqual(p.returncode,0,p.stderr)
        return json.loads(p.stdout)

    def test_before_receiver_no_visible_pending(self):
        self.assertIsNone(self.call())
        self.assertFalse(self.lab.sink.exists())

    def test_same_pending_on_resume_and_across_wire_formats(self):
        self.lab.drain(phase="after-receiver-commit",crash=True)
        first=self.call()
        self.assertEqual(first["quote"],c4.LITERAL)
        self.assertEqual(first["locator"],"riga 2")
        self.assertEqual(first["sha256"],self.lab.event["attachment_sha256"])
        self.assertEqual(first["pending"],self.lab.visible()[0][0])
        self.assertEqual(first["cursor"],"controllo-fonte")
        self.assertEqual(self.lab.notice(),[(first["pending"],0)])
        self.assertEqual(self.lab.ingest(),{"result":"duplicate"})
        self.assertEqual(self.lab.drain()["attempts"],1)
        self.assertEqual(self.lab.drain()["attempts"],0)
        self.assertEqual(self.lab.notice(),[(first["pending"],1)])
        self.assertEqual(len(self.lab.visible()),1)
        self.assertEqual(self.call(),first)
        self.assertEqual(self.call("ag-ui")["snapshot"],first)
        self.assertEqual(self.call("mcp-apps")["params"]["structuredContent"],first)
        self.assertEqual(self.call("a2ui")[1]["updateDataModel"]["value"],first)

    def test_changed_source_and_wrong_scope_not_rendered(self):
        self.lab.drain()
        self.assertIsNone(self.call(practice="OTHER",good=False))
        self.assertIsNone(self.call(revision=1,good=False))
        data=self.lab.attach.read_bytes()
        try:
            # Keep the second line and its position identical; only whole-file identity changes.
            self.lab.attach.write_bytes(data.replace(b"Registro",b"Allegato",1))
            self.assertIsNone(self.call(good=False))
        finally:
            self.lab.attach.write_bytes(data)

    def test_two_visible_rows_are_a_failure_not_two_cards(self):
        self.lab.drain(mode="naive",phase="after-receiver-commit",crash=True)
        self.assertEqual(self.lab.drain(mode="naive")["attempts"],1)
        self.assertEqual(len(self.lab.visible()),2)
        self.assertIsNone(self.call(good=False))

if __name__=="__main__":
    unittest.main(verbosity=2)
