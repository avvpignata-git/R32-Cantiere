#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" show "$pin:crates/opc/src/name.rs" > "$tmp/opc_names.rs"
cp "$here/opc_names_probe.rs" "$here/opc_inventory_probe.rs" "$here/opc_fixture_oracle.py" "$tmp/"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --version
"$1" --edition=2024 --test opc_names_probe.rs -o opc-tests
./opc-tests
"$1" --edition=2024 -Awarnings opc_inventory_probe.rs -o opc-inventory
/usr/bin/python3 -B opc_fixture_oracle.py
' _ "$rustc"
