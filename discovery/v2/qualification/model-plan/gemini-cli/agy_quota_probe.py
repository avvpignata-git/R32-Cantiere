"""Probe Google Antigravity's read-only quota command in synthetic, offline profiles."""
import ctypes
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

SETTINGS = "/tmp/home/.gemini/antigravity-cli/settings.json"
IN_ACCESS = 1
IN_OPEN = 0x20


def run(binary, data, command):
    with tempfile.TemporaryDirectory() as d:
        source = Path(d) / "settings.json"
        source.write_bytes(data)
        source.chmod(0o400)
        libc = ctypes.CDLL(None, use_errno=True)
        fd = libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
        if fd < 0:
            raise OSError(ctypes.get_errno(), "inotify_init1")
        try:
            if libc.inotify_add_watch(fd, os.fsencode(source), IN_ACCESS | IN_OPEN) < 0:
                raise OSError(ctypes.get_errno(), "inotify_add_watch")
            result = subprocess.run(
                ["unshare", "-Urn", "bwrap", "--unshare-pid", "--die-with-parent", "--clearenv",
                 "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin",
                 "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
                 "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
                 "--dir", "/tmp/home", "--dir", "/tmp/project",
                 "--dir", "/tmp/home/.gemini", "--dir", "/tmp/home/.gemini/antigravity-cli",
                 "--ro-bind", str(source), SETTINGS, "--ro-bind", binary, "/tmp/agy",
                 "--setenv", "HOME", "/tmp/home", "--setenv", "PATH", "/usr/bin:/bin",
                 "--chdir", "/tmp/project", "/tmp/agy", *command],
                env={"PATH": "/usr/bin:/bin"}, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=12, check=False,
            )
            masks = set()
            while True:
                try:
                    chunk = os.read(fd, 4096)
                except BlockingIOError:
                    break
                idx = 0
                while idx < len(chunk):
                    _, mask, _, size = struct.unpack_from("iIII", chunk, idx)
                    masks.add(mask)
                    idx += 16 + size
            return {
                "code": result.returncode,
                "stdout_empty": not result.stdout,
                "sign_in_required": b"Please sign in to view account usage" in result.stderr,
                "fixture_open_event": any(m & IN_OPEN for m in masks),
                "fixture_read_event": any(m & IN_ACCESS for m in masks),
            }
        finally:
            os.close(fd)


if __name__ == "__main__":
    binary = str(Path(sys.argv[1]).resolve(strict=True))
    settings = json.loads(Path(__file__).with_name("agy-synthetic-settings.json").read_text())
    cases = {
        "explicit_credit_fallback_off": json.dumps(settings).encode(),
        "synthetic_adverse_control_fallback_on": json.dumps(dict(settings, useG1Credits=True)).encode(),
        "synthetic_malformed_config": b"{",
    }
    out = {k: run(binary, v, ["usage", "--json"]) for k, v in cases.items()}
    for value in out.values():
        assert value["code"] == 1 and value["stdout_empty"] and value["sign_in_required"], value
    print(json.dumps({"tests": out, "prompt_sent": False, "settings_effect_certified": False}, indent=2))
