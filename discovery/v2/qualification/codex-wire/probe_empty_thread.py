"""One local empty-thread attempt. Run in an OS-isolated, offline test environment."""
import argparse
import json
import os
from pathlib import Path
import queue
import subprocess
import tempfile
import threading
import time

MAX_LINE = 128 * 1024


class ProbeError(Exception):
    pass


# Fixed public strings from the release's sandboxing/src/bwrap.rs.
# Labels are safe to log; warnings are never accepted or emitted verbatim.
_BWRAP_WARNINGS = {
    ("Codex could not find bubblewrap on PATH. "
     "Install bubblewrap with your OS package manager. "
     "See the sandbox prerequisites: "
     "https://developers.openai.com/codex/concepts/sandboxing#prerequisites. "
     "Codex will use the bundled bubblewrap in the meantime."): "missing-bwrap",
    ("Codex's Linux sandbox uses bubblewrap and needs access to create user namespaces."):
        "bwrap-user-namespaces-unavailable",
}


def config_warning_label(params):
    summary = params.get("summary") if isinstance(params, dict) else None
    return _BWRAP_WARNINGS.get(summary, "unclassified") if isinstance(summary, str) else "unclassified"


def thread_start_params(project):
    return {"cwd": str(project), "ephemeral": True,
            "sandbox": "read-only", "approvalPolicy": "never"}


def is_empty_thread(result, project):
    if not isinstance(result, dict):
        return False
    thread, sandbox = result.get("thread"), result.get("sandbox")
    if not isinstance(thread, dict) or not isinstance(sandbox, dict):
        return False
    cwd = thread.get("cwd")
    outer_cwd = result.get("cwd")
    return (thread.get("ephemeral") is True and thread.get("turns") == []
            and isinstance(cwd, str) and Path(cwd).resolve() == project.resolve()
            and isinstance(outer_cwd, str) and Path(outer_cwd).resolve() == project.resolve()
            and result.get("approvalPolicy") == "never" and sandbox.get("type") == "readOnly"
            and sandbox.get("networkAccess", False) is False)


def probe(executable, *, setup=None, next_step=None):
    with tempfile.TemporaryDirectory(prefix="r33-empty-thread-") as root:
        home, profile, project = (Path(root, n) for n in ("home", "profile", "project"))
        for directory in (home, profile, project):
            directory.mkdir()
        if setup is not None:
            setup(profile)
        # Do not inherit auth, proxy, provider or shell configuration.
        names = ("SystemRoot", "WINDIR", "COMSPEC", "PATHEXT") if os.name == "nt" else ()
        env = {name: os.environ[name] for name in names if name in os.environ}
        env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(profile),
                   TEMP=root, TMP=root, TMPDIR=root, LC_ALL="C", PATH=os.defpath)
        with subprocess.Popen([str(executable), "app-server", "--listen", "stdio://"],
                              env=env, cwd=project, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL,
                              creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0) as child:
            rows = queue.Queue(maxsize=32)
            def receive():
                try:
                    for _ in range(32):
                        line = child.stdout.readline(MAX_LINE + 1)
                        if not line.endswith(b"\n") or len(line) > MAX_LINE:
                            break
                        rows.put_nowait(json.loads(line))
                except (ValueError, OSError, queue.Full):
                    pass
                finally:
                    try:
                        rows.put_nowait(None)
                    except queue.Full:
                        pass

            def send(method, params, request_id=None):
                message = dict(method=method, params=params)
                if request_id is not None:
                    message["id"] = request_id
                child.stdin.write((json.dumps(message) + "\n").encode())
                child.stdin.flush()

            def response(request_id):
                deadline = time.monotonic() + 10
                while time.monotonic() < deadline:
                    try:
                        row = rows.get(timeout=max(0, deadline - time.monotonic()))
                    except queue.Empty:
                        break
                    if not isinstance(row, dict):
                        break
                    if "id" not in row:
                        params = row.get("params")
                        if (row.get("method") == "remoteControl/status/changed"
                                and isinstance(params, dict) and params.get("status") == "disabled"):
                            continue
                        if request_id == 2 and row.get("method") == "thread/started":
                            continue
                        method = row.get("method")
                        known = ("remoteControl/status/changed", "configWarning",
                                 "deprecationNotice", "thread/status/changed",
                                 "account/updated", "error", "thread/started")
                        label = method if method in known else "other"
                        if method == "configWarning":
                            label += "/" + config_warning_label(params)
                        raise ProbeError("unexpected notification: " + label)
                    if ("method" in row or type(row["id"]) is not int or row["id"] != request_id
                            or ("result" in row) == ("error" in row)):
                        raise ProbeError("unexpected request or invalid response")
                    return row
                raise ProbeError("no matching complete response")

            reader = threading.Thread(target=receive, daemon=True)
            reader.start()
            try:
                send("initialize", {"clientInfo": {"name": "r33-empty-thread", "version": "0.1.0"}}, 1)
                if "result" not in response(1):
                    raise ProbeError("initialize rejected")
                send("initialized", {})
                send("thread/start", thread_start_params(project), 2)
                row = response(2)
                if "error" in row:
                    err = row["error"]
                    detail = err.get("message", "") if isinstance(err, dict) else ""
                    reason = ("sandbox helper could not initialize" if isinstance(detail, str)
                              and "sandbox helper failed" in detail else "unspecified error")
                    raise ProbeError("thread/start rejected: " + reason)
                if not is_empty_thread(row.get("result"), project):
                    raise ProbeError("not a read-only empty ephemeral thread in expected workdir")
                print("Verified: read-only ephemeral thread, empty workdir, zero turns.")
                if next_step is not None:
                    next_step(row["result"], send, rows)
            finally:
                child.terminate()
                try:
                    child.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    child.kill()
                reader.join(timeout=3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codex", type=Path, help="official executable path")
    args = parser.parse_args()
    try:
        probe(args.codex.resolve(strict=True))
    except (ProbeError, OSError) as exc:
        # Never print arbitrary subprocess output, directory names, IDs or auth data.
        parser.exit(1, (str(exc) if isinstance(exc, ProbeError) else "unable to run offline probe") + "\n")
