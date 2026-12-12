#!/bin/bash
set -euo pipefail
[ "$#" -eq 3 ] || { echo "usage: bash $0 CARGO RUSTC CARGO_CACHE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
cargo="$(realpath -e "$1")"
rust="$(realpath -e "$2")"
cargocache="$(realpath -e "$3")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{Cargo.toml,Cargo.lock} "$tmp/"
mkdir "$tmp/tests"
cp "$here/../harness-matching/"{context_wire.rs,context_projection.rs,transport_budget.rs} "$tmp/tests/"
cp "$here/combined_budget.rs" "$tmp/tests/"
printf '\n#[cfg(test)]\n#[path="combined_budget.rs"]\nmod combined_budget;\n' >> "$tmp/tests/transport_budget.rs"
cd "$tmp"
unshare -Urn env -i PATH="$(dirname "$rust"):/usr/bin:/bin" LC_ALL=C.UTF-8 HOME="$tmp" \
  CARGO_HOME="$cargocache" RUSTC="$rust" RUSTFLAGS="-Dwarnings" "$cargo" test \
  --locked --offline --release --test context_wire -- --nocapture
