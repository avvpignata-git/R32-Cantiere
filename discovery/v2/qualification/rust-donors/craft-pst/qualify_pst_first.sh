#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" archive "$pin" crates/pst/src crates/pst/tests/test_support.rs |
   tar -xf - -C "$tmp" --strip-components=2
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
r="$1"; here="$2"; "$r" --version;
"$r" --edition=2024 --crate-name craft_pst --crate-type rlib src/lib.rs -o production.rlib
"$r" --edition=2024 --crate-name craft_pst --crate-type rlib --cfg "feature=\"test-support\"" \
    src/lib.rs -o libcraft_pst.rlib
"$r" --edition=2024 --test tests/test_support.rs --extern craft_pst=libcraft_pst.rlib -o pst_fixture
./pst_fixture
"$r" --edition=2024 --test "$here/pst_inventory_probe.rs" --extern craft_pst=libcraft_pst.rlib -o pst_inventory
./pst_inventory
' _ "$rustc" "$here"
