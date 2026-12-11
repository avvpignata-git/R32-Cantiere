#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" show "$pin:crates/xml/src/write.rs" |
    sed -n '/^\/\/\/ May `c` appear/,/^\/\/\/ Escapes whatever/{ /^\/\/\/ Escapes whatever/d; p; }' > "$tmp/xml_lexical.rs"
test -s "$tmp/xml_lexical.rs"
cp "$here/xml_writer_comparison.rs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --version >&2
"$1" --edition=2024 -O --test xml_writer_comparison.rs -o xml-bench-tests
./xml-bench-tests >&2
"$1" --edition=2024 -O xml_writer_comparison.rs -o xml-bench
./xml-bench
' _ "$rustc"
