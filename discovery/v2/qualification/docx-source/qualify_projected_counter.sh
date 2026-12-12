#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 RUSTC NODE" >&2; exit 2; }
p="$(cd "$(dirname "$0")/.." && pwd)"
root="$(cd "$p/../../.." && pwd)"
rust="$(realpath -e "$1")"
node="$(realpath -e "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cd "$p"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash -eu -o pipefail -c '
 "$1" --edition=2024 -D warnings harness-matching/context_wire.rs -o "$3/context"
 "$3/context" counter-lab > "$3/counter.jsonl"
 "$3/context" > "$3/ordinary.jsonl"
 R33_COUNTER_PROJECTED="$3/counter.jsonl" \
 R33_COUNTER_INPUT="$4/discovery/evidence/2026-12-12/portable-counter/INPUT/C1.json" \
 R33_PACKET="$3/ordinary.jsonl" \
 "$2" --test --test-reporter=tap docx-source/{portable_counter,lab_json,studio_fixture,negative_register,evidence_handoff_lab,source_validator_lab}.test.mjs codex-wire/{dual_wire,wire}.test.mjs
 "$1" --edition=2024 -D warnings --test harness-matching/context_wire.rs -o "$3/rust-tests"
 "$3/rust-tests"
' _ "$rust" "$node" "$tmp" "$root"
