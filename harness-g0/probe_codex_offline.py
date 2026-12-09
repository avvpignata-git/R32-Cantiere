"""Check the Codex App Server handshake using an empty profile and no model calls."""
import json
import os
from pathlib import Path
import shutil
import selectors
import time
import subprocess
from tempfile import TemporaryDirectory


def main():
    binary = shutil.which("codex")
    if binary is None:
        raise SystemExit("Codex CLI is needed for the offline probe.")
    requests = [
        {"id": 1, "method": "initialize",
         "params": {"clientInfo": {"name": "r33_g0", "version": "0.1.0"}}},
        {"method": "initialized"},
        {"id": 2, "method": "account/read", "params": {"refreshToken": False}},
        {"id": 3, "method": "account/rateLimits/read"},
    ]
    with TemporaryDirectory() as profile:
        env = {key: os.environ[key] for key in ("PATH", "LANG", "SYSTEMROOT")
               if key in os.environ}
        env["CODEX_HOME"] = str(Path(profile))
        replies = {}
        with subprocess.Popen(
            [binary, "app-server", "--listen", "stdio://"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, env=env, cwd=profile,
        ) as process, selectors.DefaultSelector() as selector:
            selector.register(process.stdout, selectors.EVENT_READ)
            pending = b""
            deadline = time.monotonic() + 20
            try:
                for request in requests:
                    process.stdin.write((json.dumps(request) + "\n").encode())
                    process.stdin.flush()
                    request_id = request.get("id")
                    while request_id is not None and request_id not in replies:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0 or not selector.select(remaining):
                            raise SystemExit("Timed out awaiting Codex App Server.")
                        chunk = os.read(process.stdout.fileno(), 65536)
                        if not chunk:
                            raise SystemExit("Codex App Server closed the protocol stream.")
                        lines = (pending + chunk).split(b"\n")
                        pending = lines.pop()
                        for line in lines:
                            message = json.loads(line)
                            if "id" in message:
                                replies[message["id"]] = message
            finally:
                process.kill()
    account = replies.get(2, {}).get("result", {})
    if "result" not in replies.get(1, {}) or "account" not in account or account["account"] is not None:
        raise SystemExit("Unexpected handshake or account state.")
    quota_reply = replies.get(3, {})
    quota_error = quota_reply.get("error", {})
    if ("result" in quota_reply or quota_error.get("code") != -32600
            or "authentication required" not in quota_error.get("message", "").lower()):
        raise SystemExit("Unexpected response to unauthenticated quota read.")
    print("Handshake verified; quota read requires authentication; no model call.")


if __name__ == "__main__":
    main()
