"""Probe the unmodified vendor binary. Reads an empty profile; never signs in or prompts."""
import json
from pathlib import Path
import re
import subprocess
import sys

binary = str(Path(sys.argv[1]).resolve(strict=True))
isolator = ["unshare", "-Urn", "bwrap", "--unshare-pid", "--die-with-parent",
    "--clearenv", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin",
    "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--dev", "/dev",
    "--proc", "/proc", "--tmpfs", "/tmp", "--dir", "/tmp/home", "--dir", "/tmp/project",
    "--ro-bind", binary, "/tmp/claude", "--setenv", "HOME", "/tmp/home", "--setenv", "PATH",
    "/usr/bin:/bin", "--setenv", "CLAUDE_CONFIG_DIR", "/tmp/home/config", "--setenv",
    "DISABLE_AUTOUPDATER", "1", "--chdir", "/tmp/project", "/tmp/claude"]

def invoke(*args):
    return subprocess.run(isolator + list(args), env={}, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=12)

version = invoke("--version")
name = re.fullmatch(rb"(\d+\.\d+\.\d+) \(Claude Code\)\s*", version.stdout)
if version.returncode != 0 or name is None:
    raise SystemExit("Unexpected vendor version output")
status = invoke("auth", "status", "--json")
obs = json.loads(status.stdout)
if (status.returncode != 1 or obs.get("loggedIn") is not False
    or obs.get("authMethod") != "none" or obs.get("apiProvider") != "firstParty"):
    raise SystemExit("Unexpected empty-profile result")
print(json.dumps({
    "version": name[1].decode("ascii"),
    "operation": "auth status --json",
    "exit_status": status.returncode,
    "logged_in": False,
    "auth_method": "none",
    "api_provider_label_only": "firstParty",
    "profile": "empty_tmpfs",
    "network": "isolated",
    "login_attempted": False,
    "inference_invoked": False,
    "subscription_billing_verified": False
}, indent=2, sort_keys=True))
