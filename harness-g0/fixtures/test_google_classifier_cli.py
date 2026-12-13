"""Offline regression checks for the two synthetic Workspace evaluators."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECKER = Path(__file__).with_name("check_google_source_validator.py")
SOURCE = dict(enumerate(("exact", "negation_omitted", "amount_changed", "partial", "source_missing"), 1))
EVIDENCE = dict(enumerate(("carrier_handoff", "planned_delivery", "reported_delivery",
                           "registration_absent", "delivery_unconfirmed"), 1))


class ClassifierCLI(unittest.TestCase):
    def run_checker(self, payload, *flags):
        with tempfile.TemporaryDirectory() as directory:
            result = Path(directory) / "result.json"
            result.write_text(payload, encoding="utf-8")
            return subprocess.run([sys.executable, str(CHECKER), *flags, str(result)],
                                  capture_output=True, text=True, timeout=10)

    def test_default_source_validator(self):
        self.assertEqual(self.run_checker(json.dumps(SOURCE)).returncode, 0)

    def test_evidence_analyst(self):
        self.assertEqual(self.run_checker(json.dumps(EVIDENCE), "--case", "evidence-analyst").returncode, 0)

    def test_rejects_unproven_delivery(self):
        result = self.run_checker(json.dumps(EVIDENCE | {5: "delivered"}), "--case", "evidence-analyst")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Question 5", result.stderr)

    def test_rejects_duplicate_ids(self):
        result = self.run_checker('{"1":"carrier_handoff","1":"carrier_handoff"}', "--case", "evidence-analyst")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Duplicate key", result.stderr)


if __name__ == "__main__":
    unittest.main()
