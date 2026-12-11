#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" archive "$pin" crates/pst/src crates/ber/src | tar -xf - -C "$tmp"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
r="$1"; here="$2"
"$r" --edition=2024 --crate-name craft_pst --crate-type rlib --cfg "feature=\"test-support\"" \
    crates/pst/src/lib.rs -o libcraft_pst.rlib
"$r" --edition=2024 --crate-name craft_ber --crate-type rlib crates/ber/src/lib.rs -o libcraft_ber.rlib
"$r" --edition=2024 --test "$here/pst_cms_composition.rs" --extern craft_pst=libcraft_pst.rlib \
    --extern craft_ber=libcraft_ber.rlib -o compose
printf "R33 demo: contenuto fittizio.\r\n" > payload.txt
openssl req -new -x509 -newkey rsa:2048 -nodes -days 1 -subj "/CN=R33 synthetic fixture" \
    -keyout local.pem -out local.crt > openssl.log 2>&1
openssl cms -sign -binary -nodetach -in payload.txt -signer local.crt -inkey local.pem \
    -outform DER -out fixture.cms
openssl cms -sign -binary -in payload.txt -signer local.crt -inkey local.pem \
    -outform DER -out detached.cms
./compose
"$r" --edition=2024 --test "$here/pst_source_excerpt.rs" --extern craft_pst=libcraft_pst.rlib \
    --extern craft_ber=libcraft_ber.rlib -o excerpt
./excerpt
' _ "$rustc" "$here"
