#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 RUSTC NODE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath -e "$1")"
node="$(realpath -e "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{dual_wire.mjs,dual_wire.test.mjs,wire.mjs,restart_peer.mjs,restart_supervisor.mjs,restart_supervisor.test.mjs,cold_worker.mjs,cold_restart.test.mjs} "$tmp/"
cp "$here/../harness-matching/"{context_wire.rs,context_projection.rs,transport_budget.rs} "$tmp/"
cd "$tmp"
unshare -Urn env -i HOME="$tmp" PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash -eu -o pipefail -c '
 "$1" --edition=2024 -D warnings context_wire.rs -o context
 ./context > packet.jsonl
 R33_PACKET=packet.jsonl "$2" --test restart_supervisor.test.mjs dual_wire.test.mjs cold_restart.test.mjs
' _ "$rust" "$node"
