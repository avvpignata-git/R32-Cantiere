#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
node="$(realpath "$1")"
rustc="$(realpath "$2")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{rust_capsule_first.rs,wire.mjs,wire.test.mjs,pipe_fixture.mjs,pipe_lab.mjs,pipe_lab.test.mjs} "$tmp/"
cp "$here/../harness-matching/context_projection.rs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --version
"$2" --version
"$2" --edition=2024 rust_capsule_first.rs -o rust-capsule
./rust-capsule > capsule.json
"$1" --test wire.test.mjs pipe_lab.test.mjs
' _ "$node" "$rustc"
