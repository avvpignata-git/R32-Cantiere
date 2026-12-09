#!/usr/bin/env bash
# Build the four variants in separate Cargo targets and alternate their execution order.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
BASE=$(realpath "$1"); FORK=$(realpath "$2"); PATCHES=$(realpath "$3")
mkdir -p "$4"; OUT=$(cd "$4" && pwd)
: "${RUST_BIN:?absolute trusted Rust toolchain bin}" "${CACHE:?absolute isolated Cargo registry cache}"
if [[ "$(uname -s)" == Darwin ]]; then
  [[ "$(uname -m)" == arm64 ]] || exit 2
  I=(sandbox-exec -p '(version 1)(allow default)(deny network*)')
else
  I=(unshare -Urn)
fi
PY=$(command -v python3)
mkdir -p "$OUT"/{tmp,fixtures}
"$PY" "$H/fixtures.py" generate "$OUT/fixtures"
pins=(4d175476c6d1f5edc677553509cf88e5178de228 e92bc8cbafedc037a54824acfa495bf5a3075a08 ddcbd7bbed5162b0023666c29d06c2b5d0d82a82 4d175476c6d1f5edc677553509cf88e5178de228)
names=(baseline parent fork port)
B=()
for i in 0 1 2 3; do
  name=${names[i]}
  W="$OUT/$name"; src=$FORK
  if (( i == 0 || i == 3 )); then src=$BASE; fi
  "$PY" "$H/prepare.py" "$src" "$W" "${pins[i]}"
  if (( i == 3 )); then bash "$H/prepare_port.sh" "$W" "$PATCHES"; fi
  mkdir -p "$W/crates/docx/tests"
  cp "$H/roundtrip.rs" "$W/crates/docx/tests/t16_moves.rs"
  cd "$W"
  if [[ "${FETCH:-0}" == 1 ]]; then
    PATH="$RUST_BIN:$PATH" HOME="$OUT/tmp" CARGO_HOME="$CACHE" "$RUST_BIN/cargo" fetch --target "$("$RUST_BIN/rustc" -vV | sed -n 's/^host: //p')"
  fi
  C=("${I[@]}" env -i PATH="$RUST_BIN:/usr/bin:/bin" HOME="$OUT/tmp" TMPDIR="$OUT/tmp" CARGO_HOME="$CACHE" CARGO_TARGET_DIR="$OUT/target-$name" "$RUST_BIN/cargo")
  "${C[@]}" tree --offline --prefix none > "$OUT/deps-$name.txt"
  "${C[@]}" test -p craft-docx --release --locked --offline --test t16_moves --no-run --message-format json > "$OUT/build-$name.jsonl"
  b=$("$PY" - "$OUT/build-$name.jsonl" <<'PY'
import json,sys
for l in open(sys.argv[1]):
    v=json.loads(l)
    if v.get("target",{}).get("name")=="t16_moves" and v.get("executable"):
        print(v["executable"])
PY
)
  [[ -x "$b" ]]
  B+=("$name=$b")
done
"${I[@]}" env -i PATH=/usr/bin:/bin HOME="$OUT/tmp" "$PY" "$H/interleave.py" "$OUT/fixtures" "$OUT/bench" "${B[@]}" > "$OUT/benchmark.json"
cat "$OUT/benchmark.json"
