#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
repo=${1:-.}
pin=2c908e34bc18e0cedf138557bb4b02bf570e981b
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
for x in casi ruoli; do
  git -C "$repo" show "$pin:discovery/evidence/r33-assistenza/input/$x.json" > "$temp/$x.json"
done
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -IB "$D/r02.py" "$temp/casi.json" "$temp/ruoli.json"
