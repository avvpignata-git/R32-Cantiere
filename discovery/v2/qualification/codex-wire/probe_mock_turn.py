"""One fixed synthetic turn through official Codex, with a localhost-only mock."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import queue
import socket
import subprocess
import sys
import threading
import time

from mock_response_first import EXPECTED_TEXT, render
from probe_empty_thread import ProbeError, probe

SCOPE = dict(project="demo-a", revision="v2")
KNOWN = {"turn/started", "turn/completed", "item/started", "item/completed",
         "item/agentMessage/delta", "thread/status/changed", "thread/tokenUsage/updated",
         "remoteControl/status/changed", "thread/name/updated", "configWarning",
         "error", "model/rerouted", "mcpServer/startupStatus/updated"}
CODE = """
import {makeTurn} from './wire.mjs';
let body = '';
for await (const chunk of process.stdin) body += chunk;
const capsule = JSON.parse(body);
const thread = process.argv[1];
const scope = {project:'demo-a',revision:'v2'};
if (makeTurn({...scope, project:'demo-b'}, capsule, thread, 3) ||
    makeTurn({...scope, revision:'v1'}, capsule, thread, 3)) process.exit(2);
const wire = makeTurn(scope, capsule, thread, 3);
if (!wire) process.exit(2);
console.log(JSON.stringify(wire));
"""


def isolated():
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise ProbeError("loopback-only isolation not present")
    if len(Path("/proc/net/route").read_text().splitlines()) != 1:
        raise ProbeError("unexpected IPv4 route")


def run(executable, node, source):
    isolated()
    if source.stat().st_size > 8192:
        raise ProbeError("unexpected capsule size")
    capsule = json.loads(source.read_text())
    if ({key: capsule.get(key) for key in SCOPE} != SCOPE or
            capsule.get("procedure") != "P2" or capsule.get("nextStep") != "Confronta la nota"
            or "Nota di prova" not in capsule.get("context", "") or "NON INOLTRARE" in capsule["context"]):
        raise ProbeError("unexpected synthetic capsule")
    counts = dict(received=0, matched=0)
    payload = render().encode()

    class Peer(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            counts["received"] += 1
            if (self.path != "/v1/responses" or counts["received"] != 1
                    or self.headers.get("Authorization") is not None):
                return self.send_error(400)
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 262144 or self.headers.get("Content-Encoding") not in (None, "identity"):
                    return self.send_error(400)
                self.connection.settimeout(4)
                input_rows = json.loads(self.rfile.read(length))["input"]
                for row in input_rows:
                    if row.get("role") != "user":
                        continue
                    for part in row.get("content", []):
                        try:
                            if part.get("type") == "input_text" and json.loads(part["text"]) == capsule:
                                counts["matched"] += 1
                        except (ValueError, KeyError, TypeError):
                            pass
            except (ValueError, KeyError, TypeError, OSError):
                return self.send_error(400)
            if counts["matched"] != 1:
                return self.send_error(400)
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    with ThreadingHTTPServer(("127.0.0.1", 0), Peer) as server:
        server_thread = threading.Thread(target=server.serve_forever, daemon=True)
        server_thread.start()

        def setup(profile):
            cfg = f"""
model = "mock-model"
model_provider = "r33_mock"
approval_policy = "never"
sandbox_mode = "read-only"
[features]
shell_tool = false
unified_exec = false
[model_providers.r33_mock]
name = "R33 mock (local only)"
base_url = "http://127.0.0.1:{server.server_port}/v1"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
"""
            (profile / "config.toml").write_text(cfg)

        def finish(result, send, rows):
            if result.get("modelProvider") != "r33_mock":
                raise ProbeError("mock provider not active")
            thread_id = result["thread"]["id"]
            request = json.loads(subprocess.check_output(
                [str(node), "--input-type=module", "-e", CODE, thread_id],
                cwd=Path(__file__).parent, input=source.read_text(), text=True, timeout=5))
            send(request["method"], request["params"], request["id"])
            deadline = time.monotonic() + 24
            turn_id = None
            completed_turn = None
            final_items = []
            seen = []
            try:
                while time.monotonic() < deadline:
                    row = rows.get(timeout=max(0, deadline-time.monotonic()))
                    if not isinstance(row, dict):
                        break
                    method = row.get("method")
                    seen.append(method if method in KNOWN else
                                "reply" if method is None and "id" in row else "other")
                    if "id" in row:
                        if method is not None or row["id"] != 3 or turn_id is not None:
                            raise ProbeError("unexpected RPC request or response")
                        if "error" in row:
                            raise ProbeError("turn request rejected")
                        turn_id = row["result"]["turn"]["id"]
                    elif method in ("item/started", "item/completed"):
                        p = row["params"]
                        if p.get("threadId") != thread_id:
                            raise ProbeError("item belongs to a different thread")
                        item = p["item"]
                        if item.get("type") not in ("agentMessage", "userMessage", "reasoning"):
                            raise ProbeError("non-text item received")
                        if method == "item/completed" and item["type"] == "agentMessage":
                            final_items.append((p.get("turnId"), item.get("text")))
                    elif method == "turn/completed":
                        p = row["params"]
                        if p.get("threadId") != thread_id:
                            raise ProbeError("completion belongs to a different thread")
                        completed_turn = (p["turn"]["id"], p["turn"]["status"])
                    elif method == "error":
                        raise ProbeError("App Server emitted an error")
                    if turn_id is not None and completed_turn is not None:
                        if (completed_turn != (turn_id, "completed") or
                                final_items != [(turn_id, EXPECTED_TEXT)] or
                                counts != {"received": 1, "matched": 1}):
                            raise ProbeError("completed reply did not match the fixed trial")
                        print("Verified: Rust capsule → official App Server → localhost fixture → matching text.")
                        return
                raise ProbeError("no complete correlated synthetic reply")
            except queue.Empty:
                raise ProbeError("synthetic response timed out") from None
            finally:
                print("Known event types:", ",".join(seen))
                print("Loopback requests:", counts["received"], "; verified payloads:", counts["matched"])

        try:
            probe(executable, setup=setup, next_step=finish)
        finally:
            server.shutdown()
            server_thread.join(timeout=3)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 4 or sys.platform != "linux":
            raise ProbeError("usage: probe_mock_turn.py CODEX NODE SYNTHETIC_CAPSULE")
        run(*(Path(p).resolve(strict=True) for p in sys.argv[1:]))
    except ProbeError as exc:
        sys.exit(str(exc))
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError):
        sys.exit("invalid setup, frame or local process")
