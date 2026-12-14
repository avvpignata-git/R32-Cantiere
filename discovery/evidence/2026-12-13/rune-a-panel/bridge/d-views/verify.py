import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("projection.py")
PENDING, SOURCES = map(Path, sys.argv[1:3])
del sys.argv[1:3]
KINDS = ("fixed", "ag-ui", "mcp-apps", "a2ui")
def run(kind, path=PENDING, scope=("fittizia", "r1"), sources=SOURCES, check=True):
    return subprocess.run([sys.executable, "-IB", str(SCRIPT), str(path), str(sources),
                           *scope, kind], text=True, capture_output=True, check=check)

def public_projection(kind, payload):
    if kind == "fixed":
        return payload
    if kind == "ag-ui":
        assert payload["type"] == "STATE_SNAPSHOT"
        return payload["snapshot"]
    if kind == "mcp-apps":
        assert payload["method"] == "ui/notifications/tool-result"
        return payload["params"]["structuredContent"]
    create, update = payload
    assert not create["createSurface"]["sendDataModel"]
    assert create["createSurface"]["surfaceId"] == update["updateDataModel"]["surfaceId"]
    return update["updateDataModel"]["value"]

class TestViews(unittest.TestCase):
    def test_same_exact_note_through_four_processes(self):
        base = PENDING.read_bytes()
        s = json.loads(base)
        serialized = [run(t).stdout for t in KINDS]
        values = [public_projection(t,json.loads(v)) for t,v in zip(KINDS,serialized)]
        for v in values:
            self.assertEqual(v,values[0])
            self.assertEqual(v["pending"],s["id"])
            self.assertEqual(v["cursor"],s["cursor"])
            self.assertEqual(v["source"],"word-nota")
            self.assertEqual(v["locator"],{"kind":"docx-story","unit":"utf8-byte",
                "story":"body/0/linked-footnote/0","start":0,"end":15})
            self.assertEqual(v["quote"],"quindici giorni")
            self.assertEqual(v["method"]["instruction"],"Non modificare la sezione approvata.")
            self.assertEqual(v["sha256"],hashlib.sha256((SOURCES / "revisions.docx").read_bytes()).hexdigest())
            self.assertNotIn("executor",v)
        self.assertEqual(base,PENDING.read_bytes())
        print("UTF-8 B senza newline:",{t:len(v.rstrip("\n").encode()) for t,v in zip(KINDS,serialized)})

    def test_dead_or_altered_view_is_not_resume_state(self):
        first = json.loads(run("ag-ui").stdout)
        first["snapshot"]["locator"]["story"] = "body/0/after"
        fresh = json.loads(run("fixed").stdout)
        self.assertNotEqual(first["snapshot"]["locator"],fresh["locator"])
        self.assertEqual(fresh, public_projection("mcp-apps",json.loads(run("mcp-apps").stdout)))
        self.assertEqual(fresh,json.loads(run("fixed").stdout))

    def test_cannot_read_other_practice_revision_or_supply_citation(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "pending.json"
            base = json.loads(PENDING.read_bytes())
            for update in ({"practice":"estranea"},{"revision":"r2"},{"quote":"inventata"}):
                f.write_text(json.dumps({**base, **update}))
                outcome = run("fixed",f,check=False)
                self.assertNotEqual(outcome.returncode,0)
                self.assertEqual(outcome.stdout,"")

    def test_original_version_checked_on_each_fresh_projection(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d); target = path / "revisions.docx"
            target.write_bytes((SOURCES / "revisions.docx").read_bytes() + b"x")
            (path / "word.log").write_bytes((SOURCES / "word.log").read_bytes())
            outcome = run("ag-ui",sources=path,check=False)
            self.assertNotEqual(outcome.returncode,0)
            self.assertEqual(outcome.stdout,"")

if __name__=="__main__":
    unittest.main(verbosity=2)
