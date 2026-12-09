#!/usr/bin/env bash
# Pass the absolute path to the vendor-installed Codex executable.
# This probe does not initiate a login, enumerate sessions or send a prompt.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"
P="$1"
[[ "$P" = /* && -x "$P" ]]
T=$(mktemp -d)
trap 'rm -rf -- "$T"' EXIT
(
  cd "$T"
  unshare -Urn env -i HOME="$T" CODEX_HOME="$T" PATH="/usr/bin:/bin" timeout 8s bash -c     '{ cat "$1"; sleep 2; } | "$2" app-server --listen stdio://' _ "$H/fixtures/codex.jsonl" "$P"
) > "$T/probe.jsonl" 2> "$T/probe.stderr"
# No raw events, account metadata, installation ID or filesystem paths are printed.
cd "$H"
python3 - "$T/probe.jsonl" <<'PY'
import json,sys
from gate import codex_account_probe,Decision
with open(sys.argv[1]) as f:
    rows=[json.loads(line) for line in f]
r0=next(row for row in rows if row.get("id")==0)
r1=next(row for row in rows if row.get("id")==1)
assert r0.get("result",{}).get("platformOs")=="linux"
assert codex_account_probe(r1)==Decision.AUTH_REQUIRED
print(json.dumps({"platform":"linux","initialize":"ok","account_read":"auth_required",
                  "provider_login_attempted":False,"inference_invoked":False,"network_namespace":"isolated"}))
PY
