#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 RUSTC NODE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath "$1")"
node="$(realpath "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{context_wire.rs,context_projection.rs,context_oracle.py,context_oracle.mjs,transport_budget.rs,transport_budget_oracle.mjs} "$tmp/"
cp "$here/../codex-wire/wire.mjs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash -eu -c '
 "$1" --edition=2024 -D warnings --test context_wire.rs -o context-tests
 ./context-tests --test-threads=1
 "$1" --edition=2024 -D warnings context_wire.rs -o context
 ./context > packet.jsonl
 python3 context_oracle.py packet.jsonl
 "$2" context_oracle.mjs packet.jsonl
 ./context budget-lab > measured.tsv
 "$2" transport_budget_oracle.mjs measured.tsv
' _ "$rust" "$node"
