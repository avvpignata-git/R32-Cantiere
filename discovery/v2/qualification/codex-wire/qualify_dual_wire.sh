#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 RUSTC NODE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath "$1")"
node="$(realpath "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{dual_wire.mjs,dual_wire.test.mjs,wire.mjs} "$tmp/"
cp "$here/../harness-matching/"{context_wire.rs,context_projection.rs,transport_budget.rs} "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash -eu -c '
 "$1" --edition=2024 -D warnings context_wire.rs -o context
 ./context > packet.jsonl
 R33_PACKET=packet.jsonl "$2" --test dual_wire.test.mjs
' _ "$rust" "$node"
