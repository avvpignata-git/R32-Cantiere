#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
repo=${1:-.}
PYTHON=$(command -v python3)
pin=2c908e34bc18e0cedf138557bb4b02bf570e981b
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
git -C "$repo" show "$pin:discovery/evidence/r33-assistenza/input/casi.json" > "$temp/casi.json"
test "$(git hash-object "$temp/casi.json")" = 835457d8055cc62498c568a1db9954052c2d5367
test "$(git hash-object "$D/../assist-r02/r05.py")" = 639174ada167e35b03d2d8cdf157dd75d687b308
ulimit -c 0
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$PYTHON" -IB "$D/verify.py" "$temp/casi.json"
