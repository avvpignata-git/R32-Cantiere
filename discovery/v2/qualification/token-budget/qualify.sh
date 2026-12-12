#!/bin/bash
set -euo pipefail
[ "$#" -eq 6 ] || { echo "usage: bash $0 CARGO RUSTC PYTHON3.12 WHEEL_DIR TOKEN_CACHE CARGO_CACHE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
cargo="$(realpath -e "$1")"
rust="$(realpath -e "$2")"
py="$(realpath -e "$3")"
wheel="$(realpath -e "$4")"
tokcache="$(realpath -e "$5")"
cargocache="$(realpath -e "$6")"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{Cargo.toml,Cargo.lock,token_oracle.py} "$tmp/"
cp -r "$here/src" "$tmp/"
cp "$here/../harness-matching/"{context_wire.rs,context_projection.rs,transport_budget.rs} "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH="$(dirname "$rust"):/usr/bin:/bin" LC_ALL=C.UTF-8 HOME="$tmp" \
  TIKTOKEN_CACHE_DIR="$tokcache" CARGO_HOME="$cargocache" RUSTC="$rust" bash -eu -o pipefail -c '
 "$2" --edition=2024 -D warnings context_wire.rs -o projection
 ./projection > packet.jsonl
 "$3" -I token_oracle.py fixtures cases packet.jsonl
 "$1" run --locked --offline --release -- cases > rust.tsv
 "$3" -I token_oracle.py compare cases rust.tsv "$4"
 ' _ "$cargo" "$rust" "$py" "$wheel"
