#!/usr/bin/env bash
# Requires the public pinned commit already present in a local checkout or bare repository.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
SRC=$(realpath "$1"); mkdir -p "$2"; OUT=$(cd "$2" && pwd)
: "${RUST_BIN:?absolute trusted Rust toolchain bin}" "${CACHE:?absolute isolated Cargo registry cache}"
PIN=32764922248316a8888aa68721cda80c368d505b
test "$(git -C "$SRC" rev-parse "$PIN^{commit}")" = "$PIN"
cd "$OUT"
test ! -e Cargo.toml
git -C "$SRC" archive "$PIN" crates/atomic/Cargo.toml crates/atomic/src LICENSE-MIT LICENSE-APACHE NOTICE | tar xf -
git -C "$SRC" show "$PIN:Cargo.lock" > Cargo.lock
cat > Cargo.toml <<'TOML'
[workspace]
resolver = "3"
members = ["crates/atomic"]
[workspace.package]
edition = "2024"
version = "0.1.0"
license = "MIT OR Apache-2.0"
rust-version = "1.95"
repository = "https://github.com/storytold/craft-libs"
[workspace.lints.rust]
TOML
mkdir -p crates/atomic/tests "$OUT/tmp"
cp "$H/snapshot.rs" crates/atomic/tests/t16_snapshot.rs
cat >> crates/atomic/Cargo.toml <<'TOML'

[[test]]
name = "t16_snapshot"
path = "tests/t16_snapshot.rs"
TOML
mode=${R33_GUARD:-0}
cli=${R33_CLI:-0}
if [[ "$cli" == 1 ]]; then mode=1; fi
if [[ "$mode" == 1 ]]; then
  cp "$H/guard.rs" crates/atomic/tests/t16_guard.rs
  cp "$H/guard.lock" Cargo.lock
  cat >> crates/atomic/Cargo.toml <<'GUARD'

[dev-dependencies]
serde = {version = "=1.0.230", features = ["derive"]}
serde_json = "=1.0.154"

[[test]]
name = "t16_guard"
path = "tests/t16_guard.rs"
GUARD
fi
if [[ "$cli" == 1 ]]; then
  cp "$H/cli/main.rs" crates/atomic/tests/t16_cli.rs
  cat >> crates/atomic/Cargo.toml <<'CLI'

[[example]]
name="t16_snapshot_cli"
path="tests/t16_cli.rs"
CLI
fi
case "$(uname -s)" in
  Darwin)
    [[ "$(uname -m)" == arm64 ]] || exit 2
    I=(sandbox-exec -p '(version 1)(allow default)(deny network*)') ;;
  Linux) I=(unshare -Urn) ;;
  *) exit 2 ;;
esac
uname -sm
"$RUST_BIN/rustc" -vV
if [[ "${FETCH:-0}" == 1 ]]; then
  PATH="$RUST_BIN:$PATH" HOME="$OUT/tmp" CARGO_HOME="$CACHE" "$RUST_BIN/cargo" fetch --target "$("$RUST_BIN/rustc" -vV | sed -n 's/^host: //p')"
fi
C=("${I[@]}" env -i PATH="$RUST_BIN:/usr/bin:/bin" HOME="$OUT/tmp" TMPDIR="$OUT/tmp" CARGO_HOME="$CACHE" CARGO_TARGET_DIR="$OUT/target" "$RUST_BIN/cargo")
"${C[@]}" tree --offline
shasum -a 256 Cargo.lock LICENSE-MIT LICENSE-APACHE NOTICE
if [[ "$mode" == 1 ]]; then
  "${C[@]}" test -p craft-atomic --release --locked --offline --test t16_guard -- --nocapture
else
  "${C[@]}" test -p craft-atomic --release --locked --offline --test t16_snapshot -- --nocapture
fi
if [[ "$cli" == 1 ]]; then
  "${C[@]}" build --release --locked --offline -p craft-atomic --example t16_snapshot_cli
  PY=$(command -v python3)
  "${I[@]}" env -i PATH=/usr/bin:/bin HOME="$OUT/tmp" TMPDIR="$OUT/tmp" "$PY" "$H/cli/e2e.py" "$OUT/target/release/examples/t16_snapshot_cli"
fi
