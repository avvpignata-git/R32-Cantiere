import os
from pathlib import Path
import tempfile
import unittest

from probe_empty_thread import ProbeError, probe

PEER = """#! /usr/bin/python3
import json, os, sys
assert sys.argv[1:] == ['app-server','--listen','stdio://']
assert not os.listdir(os.environ['CODEX_HOME']) and not os.listdir(os.getcwd())
read = lambda: json.loads(sys.stdin.readline())
send = lambda x: print(json.dumps(x), flush=True)
assert read()['method'] == 'initialize'
send(dict(method='remoteControl/status/changed',params=dict(status='REMOTE_STATUS')))
send(dict(id=1,result={}))
assert read()['method'] == 'initialized'
r=read()
assert r['method']=='thread/start' and r['params']==dict(
  cwd=os.getcwd(),ephemeral=True,sandbox='read-only',approvalPolicy='never')
send(dict(id=2,result=dict(thread=dict(ephemeral=True,turns=TURN_LIST,cwd=os.getcwd()),
  approvalPolicy='never',cwd=os.getcwd(),sandbox=dict(type='readOnly',networkAccess=NET_ACCESS))))
assert not sys.stdin.readline()
"""


@unittest.skipIf(os.name != "posix", "POSIX fixture executable; probe also designed for Windows")
class EmptyThreadTest(unittest.TestCase):
    def run_peer(self, status, turns="[]", network="False"):
        with tempfile.TemporaryDirectory() as root:
            peer = Path(root, "peer")
            peer.write_text(PEER.replace("REMOTE_STATUS", status).replace("TURN_LIST", turns).replace("NET_ACCESS", network))
            peer.chmod(0o700)
            probe(peer)

    def test_empty_thread_accepted(self):
        self.run_peer("disabled")

    def test_remote_connection_refused(self):
        with self.assertRaisesRegex(ProbeError, "unexpected notification"):
            self.run_peer("connected")

    def test_read_only_with_network_refused(self):
        with self.assertRaisesRegex(ProbeError, "not a read-only empty ephemeral thread"):
            self.run_peer("disabled", network="True")

    def test_existing_turn_refused(self):
        with self.assertRaisesRegex(ProbeError, "not a read-only empty ephemeral thread"):
            self.run_peer("disabled", "[{}]")


if __name__ == "__main__":
    unittest.main()
