#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$1
cargo=$2
rustc=$3
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
pin=de389581b4ffa2040286d022ff6af8ed980a1e9a
path=discovery/evidence/r33-rune
git -C "$repo" archive "$pin" "$path" | tar -xf - -C "$work"
python3 "$here/vendor.py" "$work/$path/Cargo.lock" "$work/vendor" > "$work/closure.tsv"
mkdir -p "$work/$path/tests"
cp "$here/literal.rs" "$work/$path/tests/literal.rs"
cd "$work/$path"
unshare -Urn env -i PATH="$(dirname "$rustc"):/usr/bin:/bin" LC_ALL=C.UTF-8 RUSTC="$rustc" CARGO_HOME="$work/cargo-home" CARGO_TARGET_DIR="$work/target" "$cargo" \
 --config 'source.crates-io.replace-with="verified-local"' \
 --config "source.verified-local.directory=\"$work/vendor\"" \
 test --release --workspace --locked --offline
