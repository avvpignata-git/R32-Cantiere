import json
from pathlib import Path
import unittest

from synthetic_profile_gate import eligible_for_offline_fixture_run as admits

GOOD = Path(__file__).with_name("agy-synthetic-settings.json").read_bytes()


class GuardTests(unittest.TestCase):
    def test_exact_fixture(self):
        self.assertTrue(admits(GOOD))

    def test_credit_switch_never_coerced(self):
        for v in (True, 0, "false", None):
            self.assertFalse(admits(json.dumps(dict(json.loads(GOOD), useG1Credits=v)).encode()))

    def test_duplicates_and_provider_override(self):
        self.assertFalse(admits(GOOD.replace(b'"useG1Credits": false', b'"useG1Credits": false, "useG1Credits": true')))
        self.assertFalse(admits(json.dumps(dict(json.loads(GOOD), modelProvider="gemini")).encode()))

    def test_permissions_are_fail_closed(self):
        p = json.loads(GOOD)
        p["permissions"]["deny"].remove("command(*)")
        self.assertFalse(admits(json.dumps(p).encode()))
        p = json.loads(GOOD)
        p["permissions"]["allow"] = ["command(*)"]
        self.assertFalse(admits(json.dumps(p).encode()))
