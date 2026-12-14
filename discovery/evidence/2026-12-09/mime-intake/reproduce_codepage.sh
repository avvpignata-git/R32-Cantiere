#!/usr/bin/env bash
# Usage: bash reproduce_codepage.sh /path/to/craft-libs /path/to/CP-txts [/path/to/rustc]
# Download upstream CP files separately, not part of this deposit; filename CP<page>.txt.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
RUSTC=${3:-$(command -v rustc)}
RUSTC=$(realpath "$RUSTC")
F=$(mktemp -d)
trap 'rm -rf -- "$F"' EXIT
pin=32764922248316a8888aa68721cda80c368d505b
git -C "$1" archive "$pin" crates/codepage/src | tar -xf - -C "$F"
test "$(git hash-object "$F/crates/codepage/src/dos.rs")" = e7954ca3937624da0ad29228c0d80b613843b509
test "$(git hash-object "$F/crates/codepage/src/lib.rs")" = 6f515888d57ecafd067bf4c5b0074fc8846ec55f
cat > "$F/dump.rs" <<'RUST'
fn main() {
    for page in [437,720,737,775,850,852,855,857,860,861,863,864,865,866,869] {
        let table=craft_codepage::dos_upper(page).expect("known DOS code page");
        print!("{page:x}");
        for ch in table { print!(" {:x}", *ch as u32); }
        println!();
    }
}
RUST
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$RUSTC" --edition=2024 --crate-type=rlib --crate-name=craft_codepage "$F/crates/codepage/src/lib.rs" -o "$F/libcraft_codepage.rlib"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$RUSTC" --edition=2024 --extern "craft_codepage=$F/libcraft_codepage.rlib" "$F/dump.rs" -o "$F/dump"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$F/dump" > "$F/upper"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -IB "$D/compare_codepage.py" "$F/upper" "$2"
