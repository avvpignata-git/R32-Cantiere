#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 NODE RUSTC" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
node="$(realpath "$1")"
rust="$(realpath "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{rust_capsule_first.rs,wire.mjs,plus_canary_first.mjs,plus_canary_first.test.mjs} "$tmp/"
cp "$here/../harness-matching/context_projection.rs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
    "$2" --edition=2024 rust_capsule_first.rs -o rust-capsule
    ./rust-capsule > mock-turn-capsule.json
    "$1" --test plus_canary_first.test.mjs
' _ "$node" "$rust"
