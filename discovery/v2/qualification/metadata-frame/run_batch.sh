#!/usr/bin/env bash
# Usage: bash run_batch.sh /absolute/path/to/t16_snapshot_cli [path/to/discovery/v2]
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
EXE="$1"
test -x "$EXE"
case "$(uname -s)" in
  Linux) I=(unshare -Urn) ;;
  Darwin) I=(sandbox-exec -p '(version 1)(allow default)(deny network*)') ;;
  *) exit 2 ;;
esac
T=$(mktemp -d)
trap 'rm -rf -- "$T"' EXIT
PY="$(command -v python3)"
IMPORT="${2:-$(cd "$D/../.." && pwd)}"
cd "$D"
"${I[@]}" env -i HOME="$T" TMPDIR="$T" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$IMPORT" R33_SNAPSHOT_CLI="$EXE" "$PY" -m unittest -v test_batch.py
"${I[@]}" env -i HOME="$T" TMPDIR="$T" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$IMPORT" "$PY" id_projection_smoke.py "$EXE"
