import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from handoff import CAP, project_context, simulate

HERE = Path(__file__).parent
FIXTURE = HERE / "project-fixture.json"


class TestHandoff(unittest.TestCase):
    def setUp(self):
        self.state = json.loads(FIXTURE.read_bytes())

    def run_cli(self, path, adapter="beta", project="demo-a"):
        return subprocess.run([sys.executable, "-B", str(HERE / "handoff.py"), str(path),
                               "--adapter", adapter, "--project", project],
                              capture_output=True, timeout=5)

    def test_two_independent_processes(self):
        cli = [self.run_cli(FIXTURE, a) for a in ("alpha", "beta")]
        self.assertTrue(all(c.returncode == 0 for c in cli))
        a, b = [json.loads(c.stdout) for c in cli]
        self.assertNotEqual(a["adapter"], b["adapter"])
        self.assertEqual(a["context_sha256"], b["context_sha256"])
        self.assertEqual(a["received"], b["received"])
        self.assertEqual(b["received"]["next_action"], "compare-samples")
        self.assertEqual(b["received"]["procedure"]["revision"], "v2")
        self.assertEqual(b["received"]["decisions"][0]["id"], "d01")
        self.assertFalse(b["provider_called"])
        self.assertFalse(b["tools_run"])

    def test_no_session_or_other_project_or_unapproved_reference(self):
        result = self.run_cli(FIXTURE)
        for marker in (b"SYNTHETIC_OLD_PROVIDER_SESSION", b"unapproved-reference", b"foreign-reference"):
            self.assertNotIn(marker, result.stdout)
        self.assertEqual(json.loads(result.stdout)["received"]["memory_refs"], ["accepted-reference"])

    def test_wrong_project_does_not_deliver_context(self):
        result = self.run_cli(FIXTURE, project="demo-b")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")

    def test_old_session_and_model_choice_are_not_identity(self):
        altered = copy.deepcopy(self.state)
        altered["previous_adapter"] = {"id": "beta", "private_session": "different"}
        a, b = [simulate(project_context(x, "demo-a"), "alpha") for x in (self.state, altered)]
        self.assertEqual(a, b)

    def test_procedure_revision_changes_context(self):
        previous = simulate(project_context(self.state, "demo-a"), "alpha")
        self.state["procedure"]["revision"] = "v3"
        self.assertNotEqual(previous["context_sha256"],
                            simulate(project_context(self.state, "demo-a"), "beta")["context_sha256"])

    def test_unknown_fields_duplicate_keys_and_large_input(self):
        for bad in (dict(self.state, authorization=True), None):
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / "fixture.json"
                variants = (json.dumps(bad).encode(), b'{"a":1,"a":2}', b" " * (CAP+1))
                for raw in variants:
                    p.write_bytes(raw)
                    r = self.run_cli(p)
                    self.assertEqual(r.returncode, 2)
                    self.assertEqual(r.stdout, b"")

    def test_numeric_approval_is_rejected(self):
        self.state["memory"][0]["approved"] = 1
        with self.assertRaises(ValueError):
            project_context(self.state, "demo-a")


if __name__ == "__main__":
    unittest.main()
