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
cp "$here/xml_text_probe.rs" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --edition=2024 xml_text_probe.rs -o xml-output
./xml-output > fixture.xml
/usr/bin/python3 -B - <<PY
import xml.etree.ElementTree as ET
text = ET.parse("fixture.xml").getroot().text
assert text == "È <qui> & là.\r\nRiga 2."
print("XML: testo Unicode, segni e CRLF preservati; NUL rifiutato prima della scrittura.")
PY
' _ "$rustc"
