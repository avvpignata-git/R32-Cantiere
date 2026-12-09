#!/usr/bin/env bash
# Run in a disposable isolated directory with no network. Needs Rust, Python/Pillow, Poppler.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
pin=32764922248316a8888aa68721cda80c368d505b
R=$(mktemp -d)
trap 'rm -rf -- "$R"' EXIT
git -C "$1" archive "$pin" crates/sniff | tar -xf - -C "$R"
cp "$D/workspace.toml" "$R/Cargo.toml"
mkdir -p "$R/crates/sniff/src/bin"
cp "$D/prefix.rs" "$R/crates/sniff/src/bin/r33_prefix.rs"
(cd "$R"; CARGO_TARGET_DIR="$R/target" cargo build --offline --quiet --release -p craft-sniff --bin r33_prefix)
python3 "$D/fixtures.py" "$R/cases" "$R/target/release/r33_prefix"
