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
    print("Handshake verified; empty profile; model and quota untested.")


if __name__ == "__main__":
    main()
