#!/bin/bash
set -euo pipefail
[ "$#" -eq 1 ] || { echo "usage: bash $0 RUSTC" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath "$1")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{route_capsule.rs,rust_capsule_first.rs} "$tmp/"
cp "$here/../harness-matching/context_projection.rs" "$tmp/"
cp "$here/../../../evidence/2026-12-11/route-evidence/route_evidence.rs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
 "$1" --edition=2024 -D warnings --test route_capsule.rs -o route-capsule-test
 ./route-capsule-test --test-threads=1
' _ "$rust"
