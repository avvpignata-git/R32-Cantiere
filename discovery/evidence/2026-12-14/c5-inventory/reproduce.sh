#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
pin=1bb12963dad746d61e218e55620152f72f03b022
bank=discovery/v2/qualification/docx-source
baseline=discovery/evidence/2026-12-14/brain-adapters/source
nodebin=$(command -v node)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
mkdir "$work/bank"
cp "$here/compare.mjs" "$here/public-input.json" "$work/"
cp -R "$here/candidate" "$work/"
for f in evidence_handoff_lab.mjs citation_quality.mjs; do
  git -C "$repo" show "$pin:$bank/$f" > "$work/bank/$f"
done
git -C "$repo" show "$pin:$baseline/resource.json" > "$work/r2.json"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$nodebin" "$work/compare.mjs"
