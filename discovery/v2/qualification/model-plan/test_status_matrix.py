import json
from pathlib import Path
import tempfile
import unittest

from status_matrix import BASE, CAP, EXPECT, PINS, matches, row


class MatrixTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / BASE).mkdir(parents=True)
        self.checkout = Path.cwd()

    def install(self, provider, data):
        (self.root / BASE / PINS[provider][0]).write_bytes(data)

    def test_historical_only(self):
        for provider in PINS:
            r = row(self.checkout, provider)
            self.assertEqual(r["offline_observation"], "native_probe_auth_required")
            self.assertEqual(r["evidence_kind"], "historical_offline")
            self.assertEqual(r["current_authentication"], "not_checked")
            self.assertEqual(r["current_transport"], "not_checked")
            self.assertIs(r["dispatch_allowed"], False)
            self.assertEqual(r["allowance_status"], "not_verified")
            self.assertEqual(r["overage_status"], "not_verified")
        self.assertIsNone(row(self.checkout, "openai")["reported_binary_version"])

    def test_missing_is_not_auth_required(self):
        for provider in PINS:
            self.assertEqual(row(self.root, provider)["offline_observation"], "evidence_missing")

    def test_forged_paid_or_logged_in_is_never_permission(self):
        for provider in PINS:
            p = json.loads((self.checkout / BASE / PINS[provider][0]).read_bytes())
            p.update({"dispatch_allowed": True, "subscription_billing_verified": True,
                      "logged_in": True, "plan": "paid", "sensitive_value": "NOT_FOR_OUTPUT"})
            self.install(provider, json.dumps(p).encode())
            r = row(self.root, provider)
            self.assertEqual(r["offline_observation"], "evidence_not_reviewed")
            self.assertIs(r["dispatch_allowed"], False)
            self.assertNotIn("NOT_FOR_OUTPUT", json.dumps(r))

    def test_unknown_binary_version_is_not_accepted(self):
        for provider in ("google", "anthropic"):
            name, _, _, key, _ = PINS[provider]
            p = json.loads((self.checkout / BASE / name).read_bytes())
            p[key] = "0.0.0"
            self.install(provider, json.dumps(p).encode())
            self.assertIsNone(row(self.root, provider)["reported_binary_version"])

    def test_oversized_and_non_utf8(self):
        self.install("google", b"x" * (CAP + 1))
        self.assertEqual(row(self.root, "google")["offline_observation"], "evidence_oversized")
        self.install("google", b"\xff")
        self.assertEqual(row(self.root, "google")["offline_observation"], "evidence_not_reviewed")

    def test_false_missing_and_zero_are_distinct(self):
        for provider, expected in EXPECT.items():
            for key, value in expected.items():
                if value is False:
                    self.assertFalse(matches({**expected, key: 0}, provider))
                    self.assertFalse(matches({k: v for k, v in expected.items() if k != key}, provider))
        self.assertFalse(matches({**EXPECT["google"], "protocol": True}, "google"))

    def test_directory_is_unreadable(self):
        (self.root / BASE / PINS["google"][0]).mkdir()
        self.assertEqual(row(self.root, "google")["offline_observation"], "evidence_unreadable")
