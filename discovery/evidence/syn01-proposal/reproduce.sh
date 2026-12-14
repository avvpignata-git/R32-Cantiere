#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$1
python=$2
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT HUP INT TERM
pin=479253a152c09a9026a0e3f08ff1556ff11f23e1
aliasday=discovery/evidence/2026-12-14
rune=discovery/evidence/2026-12-13/rune-a-panel
git -C "$repo" archive "$pin" "$aliasday/assist-r02/r05.py" "$aliasday/c4-recovery/recover.py" "$aliasday/c4-recovery/verify.py" "$rune/resolve.py" "$rune/bridge/d-views/projection.py" discovery/evidence/syn01-handoff/project.py | tar -xf - -C "$w"
git -C "$repo" show 2c908e34bc18e0cedf138557bb4b02bf570e981b:discovery/evidence/r33-assistenza/input/casi.json > "$w/casi.json"
mkdir "$w/discovery/evidence/syn01-proposal"
cp "$here/preview.py" "$here/check.py" "$w/discovery/evidence/syn01-proposal/"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$python" -IB "$w/discovery/evidence/syn01-proposal/check.py" "$w/casi.json"
