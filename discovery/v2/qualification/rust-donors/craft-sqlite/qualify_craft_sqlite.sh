#!/bin/bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
  printf '%s\n' 'usage: bash qualify_craft_sqlite.sh /absolute/path/to/pinned/craft-libs /absolute/path/to/rustc' >&2
  exit 2
fi
project="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
pin=32764922248316a8888aa68721cda80c368d505b
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
git -C "$donor" archive "$pin" crates/sqlite | tar -xf - -C "$tmp" --strip-components=2
cd "$tmp"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
r="$1"; here="$2"
"$r" --version
"$r" --edition=2024 --crate-name craft_sqlite --crate-type rlib src/lib.rs -o libcraft_sqlite.rlib
"$r" --edition=2024 --test --crate-name craft_sqlite src/lib.rs -o upstream-unit
"$r" --edition=2024 --test tests/wire.rs --extern craft_sqlite=libcraft_sqlite.rlib -o upstream-wire
"$r" --edition=2024 "$here/sqlite_snapshot_probe.rs" --extern craft_sqlite=libcraft_sqlite.rlib -o sqlite-probe
"$r" --edition=2024 "$here/sqlite_wal_prefix_probe.rs" --extern craft_sqlite=libcraft_sqlite.rlib -o sqlite-wal-probe
./upstream-unit; ./upstream-wire
/usr/bin/python3 -B "$here/compare_sqlite_snapshot.py" ./sqlite-probe
/usr/bin/python3 -B "$here/compare_sqlite_wal_prefix.py" ./sqlite-wal-probe
' _ "$rustc" "$project"
