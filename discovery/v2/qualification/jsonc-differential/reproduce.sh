#!/usr/bin/env bash
# Usage: bash reproduce.sh /path/to/craft-libs-clone
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
pin=32764922248316a8888aa68721cda80c368d505b
R=$(mktemp -d)
trap 'rm -rf -- "$R"' EXIT
git -C "$1" archive "$pin" crates/jsonc | tar -xf - -C "$R"
cp "$D/workspace.toml" "$R/Cargo.toml"
cp "$D/Cargo.lock" "$R/"
mkdir -p "$R/crates/jsonc/tests"
cp "$D/strict_edit.rs" "$R/crates/jsonc/tests/"
cd "$R"
if [[ "${2:-}" = --prepare ]]; then
    cargo fetch --locked
    exit
fi
cargo test --locked --offline -p craft-jsonc --test strict_edit
if [[ "${R33_JSONC_BENCH:-0}" == 1 ]]; then
    cargo test --release --locked --offline -p craft-jsonc --test strict_edit overhead_microbench -- --ignored --nocapture
fi
