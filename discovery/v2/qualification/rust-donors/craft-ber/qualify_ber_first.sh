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
for form in DER BER; do
    flags=()
    if [ "$form" = BER ]; then flags=(-stream); fi
    openssl cms -sign -binary -nodetach -in payload.txt -signer local.crt -inkey local.pem \
       "${flags[@]}" -outform DER -out "$form.cms"
    ./cms-probe "$form.cms" > "$form.rust.txt"
    openssl cms -verify -binary -inform DER -in "$form.cms" -noverify -out "$form.openssl.txt" \
       > openssl.stdout 2> openssl.stderr
    cmp payload.txt "$form.rust.txt"
    cmp "$form.openssl.txt" "$form.rust.txt"
    printf "%s\n" "$form: contenuto identico in byte a originale e OpenSSL."
done
openssl cms -sign -binary -in payload.txt -signer local.crt -inkey local.pem -outform DER -out detached.cms
openssl cms -verify -binary -inform DER -in detached.cms -content payload.txt -noverify \
    -out detached-reference.txt > openssl.stdout 2> openssl.stderr
cmp payload.txt detached-reference.txt
if ./cms-probe detached.cms > detached-rust.txt 2> detached-rust.err; then
    echo "Il contenuto esterno non doveva essere estratto" >&2; exit 1
fi
test ! -s detached-rust.txt
printf "%s\n" "Detached: nessun contenuto incorporato, estrattore si arresta senza produrre byte."
head -c 64 DER.cms > partial.cms
if ./cms-probe partial.cms > partial.txt 2> partial.err; then
    echo "Il contenitore incompleto non doveva produrre output" >&2; exit 1
fi
test ! -s partial.txt
printf "%s\n" "Contenitore incompleto: nessun output."
' _ "$rustc" "$here"
