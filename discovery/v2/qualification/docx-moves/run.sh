#!/usr/bin/env bash
# Requires the exact public commits, and a Cargo registry cache prepared from audited manifests.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
BASE=$(realpath "$1"); FORK=$(realpath "$2"); mkdir -p "$3"; OUT=$(cd "$3" && pwd)
: "${RUST_BIN:?absolute trusted Rust toolchain bin}" "${CACHE:?absolute isolated Cargo registry cache}"
mkdir -p "$OUT"/{fixtures,evidence,tmp}
python3 "$H/fixtures.py" generate "$OUT/fixtures"
pins=(4d175476c6d1f5edc677553509cf88e5178de228 e92bc8cbafedc037a54824acfa495bf5a3075a08 ddcbd7bbed5162b0023666c29d06c2b5d0d82a82)
labels=(baseline parent fork)
for i in 0 1 2; do
  label=${labels[i]}
  pin=${pins[i]}
  src=$FORK; if (( i == 0 )); then src=$BASE; fi
  cd "$OUT"
  W="$OUT/$label"
  [[ ! -e "$W" ]] || { echo "Use a fresh output directory" >&2; exit 1; }
  python3 "$H/prepare.py" "$src" "$W" "$pin"
  mkdir -p "$W/crates/docx/tests" "$OUT/evidence/$label"
  cp "$H/roundtrip.rs" "$W/crates/docx/tests/t16_moves.rs"
  cd "$W"
  mkdir -p "$OUT/tmp"
  E=(env -i PATH="$RUST_BIN:/usr/bin:/bin" HOME="$OUT/tmp" TMPDIR="$OUT/tmp" CARGO_HOME="$CACHE" CARGO_TARGET_DIR="${TARGET_DIR:-$OUT/target}" FIXTURES="$OUT/fixtures" OUTPUT="$OUT/evidence/$label")
  if [[ "$(uname -s)" == Darwin ]]; then
    [[ "$(uname -m)" == arm64 ]] || exit 2
    I=(sandbox-exec -p '(version 1)(allow default)(deny network*)')
  else
    I=(unshare -Urn)
  fi
  C=("${I[@]}" "${E[@]}" "$RUST_BIN/cargo")
  cp Cargo.lock "$OUT/evidence/$label/upstream.lock"
  if [[ "${FETCH:-0}" == 1 ]]; then
    PATH="$RUST_BIN:$PATH" HOME="$OUT/tmp" CARGO_HOME="$CACHE" "$RUST_BIN/cargo" fetch --target "$("$RUST_BIN/rustc" -vV | sed -n 's/^host: //p')" 2>&1 | tee "$OUT/evidence/$label/fetch.log"
  fi
  "${C[@]}" tree --offline --prefix none > "$OUT/evidence/$label/deps.txt"
  cp Cargo.lock "$OUT/evidence/$label/reduced.lock"
  shasum -a 256 Cargo.lock LICENSE-MIT LICENSE-APACHE NOTICE > "$OUT/evidence/$label/sha256.txt"
  "${C[@]}" test -p craft-docx --release --locked --offline --test t16_moves -- --nocapture 2>&1 | tee "$OUT/evidence/$label/test.log"
done
python3 "$H/fixtures.py" check "$OUT" > "$OUT/evidence/oracle.json"
