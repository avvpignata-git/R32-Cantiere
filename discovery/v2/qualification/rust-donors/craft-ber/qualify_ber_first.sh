#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" show "$pin:crates/ber/src/lib.rs" > "$tmp/ber.rs"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
r="$1"; here="$2"
openssl version
"$r" --edition=2024 --crate-name craft_ber --crate-type rlib ber.rs -o libcraft_ber.rlib
"$r" --edition=2024 --crate-name craft_ber --test ber.rs -o ber-unit
./ber-unit
"$r" --edition=2024 "$here/cms_content_probe.rs" --extern craft_ber=libcraft_ber.rlib -o cms-probe
printf "R33 demo: allegato fittizio.\r\n" > payload.txt
openssl req -new -x509 -newkey rsa:2048 -nodes -days 1 -subj "/CN=R33 synthetic fixture" \
   -keyout local.pem -out local.crt > openssl.log 2>&1
openssl cms -sign -binary -nodetach -in payload.txt -signer local.crt -inkey local.pem \
   -outform DER -out fixture.cms
./cms-probe fixture.cms > result.txt
cmp payload.txt result.txt
printf "%s\n" "CMS DER sintetico: contenuto estratto identico in byte. Nessuna verifica della firma."
' _ "$rustc" "$here"
