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
cp "$here/xml_text_probe.rs" "$here/xml_oracle.py" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --version
"$1" --edition=2024 --test xml_text_probe.rs -o xml-tests
./xml-tests
"$1" --edition=2024 xml_text_probe.rs -o xml-output
./xml-output > fixture.xml
/usr/bin/python3 -B xml_oracle.py
' _ "$rustc"
