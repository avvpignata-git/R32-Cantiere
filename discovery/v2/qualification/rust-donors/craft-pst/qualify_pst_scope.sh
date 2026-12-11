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
for file in work_citations source_slice prepared_source work_selection context_projection draft_projection; do
    cp "$here/../../harness-matching/$file.rs" "$tmp/$file.rs"
done
cp "$here/"{pst_scope_probe,pst_inventory_probe,read_embedded}.rs "$tmp/"
printf '\n#[cfg(test)]\ninclude!("pst_scope_probe.rs");\n' >> "$tmp/work_citations.rs"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
r="$1"; "$r" --version;
"$r" --edition=2024 --crate-name craft_pst --crate-type rlib --cfg "feature=\"test-support\"" \
    crates/pst/src/lib.rs -o libcraft_pst.rlib
"$r" --edition=2024 --crate-name craft_ber --crate-type rlib crates/ber/src/lib.rs -o libcraft_ber.rlib
"$r" --edition=2024 --test work_citations.rs --extern craft_pst=libcraft_pst.rlib \
    --extern craft_ber=libcraft_ber.rlib -o scope
printf "nota\nÈ la fonte.\nsuffisso uno\n" > original.txt
printf "nota\nÈ la fonte.\nsuffisso due\n" > changed.txt
/usr/bin/sha256sum original.txt > payload.sha256
openssl req -new -x509 -newkey rsa:2048 -nodes -days 1 -subj "/CN=R33 synthetic fixture" \
    -keyout local.pem -out local.crt > openssl.log 2>&1
for version in original changed; do
    openssl cms -sign -binary -nodetach -in "$version.txt" -signer local.crt -inkey local.pem \
        -outform DER -out "scope-$version.cms"
done
./scope
' _ "$rustc"
