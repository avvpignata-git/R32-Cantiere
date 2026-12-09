#!/usr/bin/env bash
# Usage: bash reproduce.sh /path/to/craft-anything-clone
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
pin=214a5491f50eb2a5af3cb026bff88ed71fb0d979
R=$(mktemp -d)
trap 'rm -rf -- "$R"' EXIT
git -C "$1" archive "$pin" crates/evidence | tar -xf - -C "$R"
mv "$R/crates/evidence" "$R/evidence"
cp "$D/workspace.toml" "$R/Cargo.toml"
cp "$D/Cargo.lock" "$R/Cargo.lock"
cd "$R"
if [[ "${2:-}" == --prepare ]]; then
    cargo fetch --locked
    exit
fi
node "$D/oracle.js" > "$R/oracle.json"
cmp "$R/oracle.json" "$D/oracle.json"
export R33_EVIDENCE_ORACLE="$R/oracle.json"
mkdir -p "$R/evidence/tests"
cp "$D/r33_identity.rs" "$R/evidence/tests/"
cargo test --locked --offline --test r33_identity
if [[ "${R33_EVIDENCE_BENCH:-0}" == 1 ]]; then
    cargo test --release --locked --offline --test r33_identity hash_microbench -- --ignored --nocapture
fi
I="$D"
if [[ ! -f "$I/evidence_import.py" ]]; then I="$(cd "$D/../.." && pwd)"; fi
cd "$D"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$I" python3 -m unittest -v test_evidence_import test_identity_import
