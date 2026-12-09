#!/usr/bin/env bash
# Usage: bash reproduce.sh /path/to/craft-libs-clone
# Prefetch the exact locked dependencies in a dedicated CARGO_HOME using cargo fetch --locked.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
pin=32764922248316a8888aa68721cda80c368d505b
R=$(mktemp -d)
trap 'rm -rf -- "$R"' EXIT
git -C "$1" archive "$pin" crates/mime crates/codepage | tar -xf - -C "$R"
# Remove only unrelated upstream test dependencies; library files remain unchanged.
python3 -c 'from pathlib import Path; import sys; p = Path(sys.argv[1]); old = p.read_text(); tail = "\n[dev-dependencies]\ncraft-testkit = { workspace = true }\nproptest = { workspace = true }\n"; assert old.endswith(tail); p.write_text(old.removesuffix(tail) + "\n")' "$R/crates/mime/Cargo.toml"
python3 -c 'from pathlib import Path; import sys; p = Path(sys.argv[1]); old = p.read_text(); tail = "\n[dev-dependencies]\nencoding_rs = { workspace = true }\n"; assert old.endswith(tail); p.write_text(old.removesuffix(tail) + "\n")' "$R/crates/codepage/Cargo.toml"
cp "$D/workspace.toml" "$R/Cargo.toml"
cp "$D/Cargo.lock" "$R/Cargo.lock"
if [[ "${2:-}" = --prepare ]]; then
    # This optional stage only prepares the dependency cache; run it before entering offline isolation.
    (cd "$R"; cargo fetch --locked)
    exit
fi
python3 "$D/fixtures.py" "$R/crates/mime/tests/r33-fixtures"
cp "$D/strict.rs" "$R/crates/mime/tests/r33_mime.rs"
cd "$R"
cargo test --locked --offline -p craft-mime --test r33_mime
if [[ "${R33_MIME_BENCH:-0}" == 1 ]]; then
    cargo test --release --locked --offline -p craft-mime --test r33_mime bounded_microbench -- --ignored --nocapture
fi
