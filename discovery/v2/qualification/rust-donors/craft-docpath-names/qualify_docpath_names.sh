#!/bin/bash
set -euo pipefail
[ "$#" -eq 2 ]
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" archive "$pin" crates/docpath/src/names.rs crates/docpath/src/names_tests.rs |
  tar -xf - -C "$tmp" --strip-components=3
cp "$here/docpath_names_probe.rs" "$tmp/lib.rs"
git -C "$donor" show "$pin:crates/docpath/src/lib.rs" | sed -n '/^fn is_dos_device(/,/^}/p' > "$tmp/device.rs"
test -s "$tmp/device.rs"
cat "$tmp/device.rs" >> "$tmp/lib.rs"
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$1" --edition=2024 --test lib.rs -o names-probe; ./names-probe
' _ "$rustc"
