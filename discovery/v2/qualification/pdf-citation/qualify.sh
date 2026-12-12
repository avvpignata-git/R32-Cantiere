#!/bin/bash
set -euo pipefail
[ "$#" -eq 6 ] || { [ "$#" -eq 7 ] && [ "$7" = anchor ]; } || { echo "usage: bash $0 PDFCRAFT_GIT CRAFT_LIBS_GIT CARGO RUSTC REGISTRY_CACHE PDFTOTEXT [anchor]" >&2; exit 2; }
p="$(realpath -e "$1")"
c="$(realpath -e "$2")"
cargo="$(realpath -e "$3")"
rust="$(realpath -e "$4")"
cache="$(realpath -e "$5")"
poppler="$(realpath -e "$6")"
d="$(cd "$(dirname "$0")" && pwd)"
pc=48e99a2f6ba1c27626429a0589dc7c504a3ab8a4
cl=9888a585552d872ec94734daf064f96a0a25c41e
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
mkdir -p src home
git -C "$p" archive "$pc" crates/render/src/text.rs crates/render/src/text crates/cos/src | tar -xf -
git -C "$c" archive "$cl" crates/pdf/src crates/stream-codecs/src vendor/hayro-{syntax,interpret,cmap,postscript,jbig2} | tar -xf -
cp -r crates/render/src/text{.rs,} src/
cp "$d/probe.rs" src/main.rs
cp "$d/"{Cargo.toml,Cargo.lock} .
cp "$d/cos.toml" crates/cos/Cargo.toml
cp "$d/pdf.toml" crates/pdf/Cargo.toml
cp "$d/stream-codecs.toml" crates/stream-codecs/Cargo.toml
git -C "$p" show "$pc:Cargo.lock" > upstream.lock
unshare -Urn env -i HOME="$tmp/home" PATH="$(dirname "$rust"):/usr/bin:/bin" LC_ALL=C.UTF-8     CARGO_HOME="$cache" RUSTC="$rust" bash -eu -o pipefail -c '
    python3 "$2/fixture.py" synthetic.pdf
    sha256sum synthetic.pdf
    "$1" run --locked --offline -- synthetic.pdf > rust.tsv
    "$1" metadata --locked --offline --format-version 1 --filter-platform x86_64-unknown-linux-gnu > metadata.json
    "$3" -v 2>&1 | head -n 1
    for p in 1 2; do "$3" -f "$p" -l "$p" -enc UTF-8 -nopgbrk synthetic.pdf "page-$p.txt"; done
    python3 "$2/compare.py"
    cat rust.tsv
    if [ "$4" = anchor ]; then
        python3 "$2/fixture.py" repetitions.pdf repeat
        "$3" -f 1 -l 1 -enc UTF-8 -nopgbrk repetitions.pdf repetitions.txt
        grep -qx "quindici giorni" repetitions.txt
        sed -i "/^\\[dependencies\\]/a sha2=\"=0.11.1\"" Cargo.toml
        cp "$2/anchor.lock" Cargo.lock
        cp "$2/anchor_probe.rs" src/main.rs
        "$1" run --locked --offline -- synthetic.pdf repetitions.pdf
    fi
' _ "$cargo" "$d" "$poppler" "${7:-extract-only}"
