import dataclasses
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler
from itertools import count
import json
from pathlib import Path
import sys
import socket
import threading
import unittest
from unittest.mock import patch

from ollama_local_lab import MODEL, LIMIT, invoke, scope_of, strict_json

PACKET=Path(sys.argv.pop(1)).read_bytes().split(b"\n",1)[0]
EXPECTED="demo-a|v2|Il termine è di quindici giorni"
SCOPE=scope_of(PACKET)
GOOD={"model":MODEL,"done":True,"done_reason":"stop",
      "message":{"role":"assistant","content":EXPECTED}}

def encoded(x):
    return json.dumps(x,ensure_ascii=False).encode()

CASES={}
PORTS=count(20000)

class Case:
    def __init__(self,status=200,raw=encoded(GOOD),ctype="application/json",loc=None):
        self.status,self.raw,self.ctype,self.loc=status,raw,ctype,loc
        self.seen=[]
        self.inventories={}
    def __enter__(self):
        case=self
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*_): pass
            def do_POST(self):
                raw=self.rfile.read(int(self.headers["Content-Length"]))
                case.seen.append((self.path,strict_json(raw)))
                self.send_response(case.status)
                self.send_header("Content-Type",case.ctype)
                self.send_header("Content-Length",str(len(case.raw)))
                if case.loc: self.send_header("Location",case.loc)
                self.end_headers()
                self.wfile.write(case.raw)
            def do_GET(self):
                case.seen.append((self.path,None))
                payload = case.inventories.get(self.path, [])
                status, raw = payload.pop(0) if payload else (404,b"")
                self.send_response(status)
                self.send_header("Content-Type","application/json")
                self.send_header("Content-Length",str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
        self.port=next(PORTS)
        self.handler=Handler
        self.threads=[]
        CASES[self.port]=self
        return self
    def connect(self,timeout):
        client,server=socket.socketpair()
        client.settimeout(timeout)
        def serve():
            with server:
                self.handler(server,("127.0.0.1",self.port),None)
        t=threading.Thread(target=serve,daemon=True)
        self.threads.append(t)
        t.start()
        return client
    def __exit__(self,*_):
        CASES.pop(self.port)
        for t in self.threads:
            t.join(timeout=1)
            assert not t.is_alive()

def fixture_connect(connection):
    host,port=connection.host,connection.port
    if host!="127.0.0.1" or port not in CASES:
        raise AssertionError(f"attempted nonfixture destination: {address!r}")
    connection.sock=CASES[port].connect(connection.timeout)

class TestLoopback(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(HTTPConnection,"connect",fixture_connect))

    def test_exact_context_crosses_real_sockets(self):
        with Case() as peer:
            self.assertEqual(invoke(PACKET,lambda:SCOPE,peer.port),EXPECTED)
            self.assertEqual(peer.seen,[("/api/chat",{
                "model":MODEL,"stream":False,"messages":[
                    {"role":"user","content":PACKET.decode()}]})])

    def test_wrong_version_or_digest_stops_before_request(self):
        with Case() as peer:
            self.assertIsNone(invoke(PACKET,lambda:dataclasses.replace(SCOPE,revision="v3"),peer.port))
            self.assertIsNone(invoke(PACKET,lambda:dataclasses.replace(SCOPE,digest="old"),peer.port))
            self.assertEqual(peer.seen,[])

    def test_changed_authority_during_request_discards_result(self):
        with Case() as peer:
            states=iter([SCOPE,dataclasses.replace(SCOPE,revision="v3")])
            self.assertIsNone(invoke(PACKET,lambda:next(states),peer.port))
            self.assertEqual(len(peer.seen),1)

    def test_redirect_is_never_followed(self):
        with Case() as alternate:
            with Case(307,b"",loc=f"http://127.0.0.1:{alternate.port}/alternative") as peer:
                self.assertIsNone(invoke(PACKET,lambda:SCOPE,peer.port))
            self.assertEqual(len(peer.seen),1)
            self.assertEqual(alternate.seen,[])

    def test_incomplete_or_wrong_model(self):
        for response in ({**GOOD,"done":False},{**GOOD,"done_reason":"length"},{**GOOD,"model":"other"}):
            with Case(raw=encoded(response)) as peer:
                self.assertIsNone(invoke(PACKET,lambda:SCOPE,peer.port))
                self.assertEqual(len(peer.seen),1)

    def test_tools_and_non_assistant_reply_are_rejected(self):
        for message in ({**GOOD["message"],"tool_calls":[{"function":{"name":"fixture"}}]},
                        {**GOOD["message"],"role":"user"}):
            with Case(raw=encoded({**GOOD,"message":message})) as peer:
                self.assertIsNone(invoke(PACKET,lambda:SCOPE,peer.port))
                self.assertEqual(len(peer.seen),1)

    def test_malformed_or_oversized_results_are_rejected(self):
        for raw in (b"\xff",b"{",b'{"model":"other",'+encoded(GOOD)[1:],b" "*(LIMIT+1)):
            with Case(raw=raw) as peer:
                self.assertIsNone(invoke(PACKET,lambda:SCOPE,peer.port))
                self.assertEqual(len(peer.seen),1)

if __name__=="__main__":
    unittest.main(verbosity=2)
