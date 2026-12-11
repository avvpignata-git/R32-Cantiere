#!/bin/bash
set -euo pipefail
[ "$#" -eq 4 ] || { echo "usage: bash $0 NODE RUSTC CODEX PYTHON_WITH_JSONSCHEMA" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
node="$(realpath "$1")"
rustc="$(realpath "$2")"
codex="$(realpath "$3")"
python="$(realpath "$4")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{rust_capsule_first.rs,wire.mjs,pipe_fixture.mjs,check_pipe_schema.py} "$tmp/"
cp "$here/../harness-matching/context_projection.rs" "$tmp/"
cd "$tmp"
mkdir home
unshare -Urn env -i HOME="$tmp/home" PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$3" --version
"$3" app-server generate-json-schema --out schema
"$2" --edition=2024 rust_capsule_first.rs -o rust-capsule
./rust-capsule > capsule.json
"$4" check_pipe_schema.py schema "$1"
' _ "$node" "$rustc" "$codex" "$python"
