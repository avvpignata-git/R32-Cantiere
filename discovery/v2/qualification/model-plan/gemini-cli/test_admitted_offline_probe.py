import json
import unittest
from unittest.mock import Mock

from admitted_offline_probe import FIXTURE, check_then_probe

GOOD = FIXTURE.read_bytes()


class LaunchTests(unittest.TestCase):
    def assert_rejected(self, raw):
        spy = Mock()
        self.assertEqual(check_then_probe("unused", raw, runner=spy),
                         {"launched": False, "reason": "synthetic_settings_rejected"})
        spy.assert_not_called()

    def test_bad_fixtures_never_reach_runner(self):
        for raw in (b'{', b'\xff', GOOD + b' ' * 4097,
                    GOOD.replace(b'"useG1Credits": false', b'"useG1Credits": false, "useG1Credits": true')):
            self.assert_rejected(raw)

    def test_extras_and_route_overrides_never_reach_runner(self):
        for patch in ({"useG1Credits": True}, {"useG1Credits": 0}, {"modelProvider": "gemini"},
                      {"apiKey": "synthetic"}, {"agentMode": "auto"}, {"modelEndpoint": "synthetic"}):
            self.assert_rejected(json.dumps(dict(json.loads(GOOD), **patch)).encode())

    def test_incomplete_or_conflicting_permissions_never_reach_runner(self):
        for perms in ({"deny": ["read_file(*)"]},
                      dict(json.loads(GOOD)["permissions"], allow=["command(*)"])):
            self.assert_rejected(json.dumps(dict(json.loads(GOOD), permissions=perms)).encode())

    def test_exact_bytes_and_fixed_command_forwarded_once(self):
        spy = Mock(return_value={"code": 1})
        r = check_then_probe("synthetic-bin", GOOD, runner=spy)
        spy.assert_called_once_with("synthetic-bin", GOOD, ["usage", "--json"])
        self.assertEqual(r, {"launched": True, "observation": {"code": 1}})


if __name__ == "__main__":
    unittest.main()
