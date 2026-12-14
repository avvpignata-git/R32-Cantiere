#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$1
python=$2
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT HUP INT TERM
git -C "$repo" show 2c908e34bc18e0cedf138557bb4b02bf570e981b:discovery/evidence/r33-assistenza/input/casi.json > "$w/casi.json"
git -C "$repo" show 9ad8eeec689bf40674bef0ce29fd193f516fb4e9:discovery/evidence/2026-12-14/c4-recovery/verify.py > "$w/c4.py"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$python" -B "$here/check.py" "$w/casi.json" "$w/c4.py"
