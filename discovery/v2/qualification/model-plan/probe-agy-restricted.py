#!/usr/bin/env python3
"""Read-only ACP qualification against vendor agy; no login, tools, or prompt."""
import json
import os
from pathlib import Path
import selectors
import subprocess
import sys
import time

binary = str(Path(sys.argv[1]).resolve(strict=True))
command = ["unshare", "-Urn", "bwrap", "--unshare-pid", "--die-with-parent",
           "--clearenv", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin",
           "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
           "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
           "--dir", "/tmp/home", "--dir", "/tmp/project",
           "--ro-bind", binary, "/tmp/agy", "--setenv", "HOME", "/tmp/home",
           "--setenv", "PATH", "/usr/bin:/bin", "--chdir", "/tmp/project",
           "/tmp/agy", "acp", "--stdio", "--disable-telemetry", "--sandbox", "--include-default-customizations=false"]

with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                      stderr=subprocess.DEVNULL) as proc, selectors.DefaultSelector() as reader:
    reader.register(proc.stdout, selectors.EVENT_READ)
    pending = bytearray()

    def step(idx, method, params):
        request = dict(jsonrpc="2.0", id=idx, method=method, params=params)
        proc.stdin.write(json.dumps(request).encode() + b"\n")
        proc.stdin.flush()
        deadline = time.monotonic() + 10
        while b"\n" not in pending:
            if not reader.select(max(0, deadline - time.monotonic())):
                raise TimeoutError(method)
            chunk = os.read(proc.stdout.fileno(), 4096)
            if not chunk:
                raise RuntimeError(f"{method}: stdout closed")
            pending.extend(chunk)
            if len(pending) > 65536:
                raise ValueError(f"{method}: reply too large")
        line, _, rest = pending.partition(b"\n")
        pending[:] = rest
        reply = json.loads(line)
        if reply.get("jsonrpc") != "2.0" or type(reply.get("id")) is not int or reply["id"] != idx or "method" in reply:
            raise ValueError(f"{method}: unexpected reply")
        return reply

    try:
        init = step(0, "initialize", {
            "protocolVersion": 1,
            "clientCapabilities": {"fs": {"readTextFile": False, "writeTextFile": False}, "terminal": False},
            "clientInfo": {"name": "r33-contract-probe", "version": "0.1.0"},
        })["result"]
        methods = sorted(item["id"] for item in init["authMethods"])
        if init["protocolVersion"] != 1 or "oauth-personal" not in methods:
            raise ValueError("unexpected ACP version or missing personal OAuth")
        new = step(1, "session/new", {"cwd": "/tmp/project", "mcpServers": []})
        if "result" in new or new.get("error", {}).get("code") != -32000 or new["error"].get("message") != "Authentication required":
            raise ValueError("empty profile did not return expected auth refusal")
        evidence = {"binary_version": init["agentInfo"]["version"], "protocol": 1,
                    "transport": "stdio", "auth_methods_advertised_not_used": methods,
                    "session_new_empty_profile": "auth_required", "error_code": -32000,
                    "network": "isolated", "project": "empty_tmpfs", "login_attempted": False,
                    "prompt_sent": False, "subscription_billing_verified": False}
    finally:
        proc.stdin.close()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()

print(json.dumps(evidence, indent=2, sort_keys=True))
