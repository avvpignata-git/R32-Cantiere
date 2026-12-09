import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from decision_review import evaluate, MAX_BYTES

HERE = Path(__file__).parent
HANDOFF = HERE.parent / "harness-handoff"
if not (HANDOFF / "handoff.py").is_file():  # flat standalone delivery bundle
    HANDOFF = HERE


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.state = self.root / "local.json"
        self.model = self.root / "model.json"
        fixture = json.loads((HANDOFF / "project-fixture.json").read_text())
        fixture["decisions"].append({"id": "d02", "text": "Usare l'ordine approvato."})
        self.project = self.root / "project.json"
        self.project.write_text(json.dumps(fixture))
        self.old = self.handoff("alpha")
        self.new = self.handoff("beta")
        self.state.write_bytes(self.old)
        self.checkpoint = json.loads(self.old)
        self.good = {"project": "demo-a", "context_sha256": self.checkpoint["context_sha256"],
                     "acknowledged_decision_ids": ["d02", "d01"]}

    def handoff(self, adapter):
        return subprocess.check_output([sys.executable, "-B", str(HANDOFF / "handoff.py"),
                                        str(self.project), "--project", "demo-a", "--adapter", adapter], timeout=5)

    def verify(self, output, status):
        before = (self.state.read_bytes(), self.project.read_bytes())
        self.model.write_bytes(output if isinstance(output, bytes) else json.dumps(output).encode())
        proc = subprocess.run([sys.executable, "-B", str(HERE / "decision_review.py"),
                               str(self.state), str(self.model)], capture_output=True, timeout=5)
        self.assertEqual(proc.returncode, 0 if status == "acknowledged" else 2)
        self.assertEqual(json.loads(proc.stdout), {"resume_status": status, "decision_writes": 0})
        self.assertEqual(before, (self.state.read_bytes(), self.project.read_bytes()))

    def test_resume_between_two_processes_without_rewriting(self):
        self.assertEqual(json.loads(self.new)["context_sha256"], self.good["context_sha256"])
        self.verify(self.good, "acknowledged")

    def test_duplicate_or_missing_decision_stops(self):
        self.verify(dict(self.good, acknowledged_decision_ids=["d01", "d01", "d02"]), "ambiguous_decisions")
        self.verify(dict(self.good, acknowledged_decision_ids=["d01"]), "different_decisions")

    def test_new_id_cannot_be_substituted(self):
        self.verify(dict(self.good, acknowledged_decision_ids=["d01", "d03"]), "different_decisions")

    def test_text_or_permission_is_not_an_acknowledgment(self):
        for extra in ({"decisions": [{"id": "d01", "text": "SENTINEL"}]}, {"approved": True}):
            self.verify(dict(self.good, **extra), "invalid_adapter_output")

    def test_cross_project_and_outdated_context(self):
        self.verify(dict(self.good, project="demo-b"), "different_project")
        fixture = json.loads(self.project.read_bytes())
        fixture["procedure"]["revision"] = "v3"
        self.project.write_text(json.dumps(fixture))
        self.state.write_bytes(self.handoff("beta"))
        self.verify(self.good, "context_changed")

    def test_invalid_claims_emit_no_model_text(self):
        for raw in (b'{"x":1,"x":2}', b" " * (MAX_BYTES + 1), b"\xff"):
            self.verify(raw, "invalid_adapter_output")

    def test_no_local_source_or_wrong_local_digest(self):
        self.assertEqual(evaluate(self.good, self.good)["resume_status"], "local_context_missing")
        local = copy.deepcopy(self.checkpoint)
        local["received"]["decisions"][0]["text"] = "modified after sealing"
        self.state.write_text(json.dumps(local))
        self.verify(self.good, "local_context_missing")
