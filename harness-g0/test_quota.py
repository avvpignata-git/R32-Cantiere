"""Exercise the Codex quota probe with synthetic JSON-RPC replies."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class QuotaProbeTest(unittest.TestCase):
    def run_probe(self, account_type, *, interleave=False):
        probe = Path(__file__).with_name("probe_codex_offline.py").resolve()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            codex = root / "codex"
            codex.write_text(
                f"#!{sys.executable}\n"
                "import json, sys\n"
                "from pathlib import Path\n"
                "for line in sys.stdin:\n"
                "    call = json.loads(line)\n"
                "    with Path(__file__).with_name('calls').open('a') as log:\n"
                "        print(call['method'], file=log)\n"
                "    if 'id' not in call: continue\n"
                f"    account = {{'type': {account_type!r}, 'email': 'sample@example.invalid'}}\n"
                "    limits = {'primary': {'usedPercent': 12, 'opaque': 'sample'}}\n"
                "    results = {1: {}, 2: {'account': account}, 3: {'rateLimits': limits}}\n"
                f"    if {interleave!r} and call['id'] == 2:\n"
                "        print(json.dumps({'id': 2, 'method': 'synthetic/event'}), flush=True)\n"
                "        sys.stdout.flush()\n"
                "        __import__('time').sleep(0.1)\n"
                "    print(json.dumps({'id': call['id'], 'result': results[call['id']]}), flush=True)\n",
                encoding="utf-8",
            )
            codex.chmod(0o700)
            env = dict(os.environ, PATH=f"{root}{os.pathsep}{os.environ['PATH']}")
            result = subprocess.run(
                [sys.executable, str(probe), "--chatgpt-profile", str(root)],
                cwd=root, env=env, capture_output=True, text=True, timeout=25,
            )
            return result, (root / "calls").read_text().splitlines()

    def test_chatgpt_quota_output_excludes_identifiers(self):
        result, calls = self.run_probe("chatgpt")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"primary": {"usedPercent": 12}, "secondary": {}})
        self.assertEqual(calls, ["initialize", "initialized", "account/read", "account/rateLimits/read"])

    def test_incoming_request_with_same_id_does_not_replace_account_reply(self):
        result, calls = self.run_probe("chatgpt", interleave=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(calls[-1], "account/rateLimits/read")

    def test_api_key_stops_before_quota_read(self):
        result, calls = self.run_probe("apiKey")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(calls, ["initialize", "initialized", "account/read"])


if __name__ == "__main__":
    unittest.main()
