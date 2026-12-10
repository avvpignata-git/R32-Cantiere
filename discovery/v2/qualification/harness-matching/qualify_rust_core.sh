#!/bin/sh
# Offline qualification of the T16 Rust research harness, not a provider demo.
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ "$#" -ne 0 ]; then
    echo 'Usage: RUSTC=/absolute/path/to/rustc sh qualify_rust_core.sh' >&2
    exit 2
fi
rustc=${RUSTC:-$(command -v rustc || true)}
case "$rustc" in /*) ;; *) echo 'RUSTC must be an absolute path to the local rustc binary' >&2; exit 2 ;; esac
for executable in "$rustc" /usr/bin/unshare /usr/bin/python3 /usr/bin/sha256sum; do
    [ -x "$executable" ] || { printf 'Missing executable: %s\n' "$executable" >&2; exit 2; }
done
isolate() { /usr/bin/unshare -Urn /usr/bin/env -i PATH=/usr/bin:/bin LC_ALL=C "$@"; }
if ! isolate /bin/true; then
    echo 'Offline isolation is required; nothing was compiled or tested' >&2
    exit 2
fi
version=$(isolate "$rustc" --version) || { echo 'Cannot run local rustc in isolation' >&2; exit 2; }
case "$version" in
    "rustc 1.100.1 "*) ;;
    *) printf 'Expected qualified rustc 1.100.1, got: %s\n' "$version" >&2; exit 2;;
esac
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
build_and_run() {
    input=$1
    binary=$2
    isolate "$rustc" --edition=2021 -O --test "$input" -o "$binary"
    isolate "$binary" --test-threads=1
}
run_differential() {
    label=$1
    generator=$2
    target="$scratch/$label"
    mkdir "$target"
    printf '\n[Suite: %s]\n' "$label"
    isolate /usr/bin/python3 -B "$src/$generator" "$target/generated.rs"
    build_and_run "$target/generated.rs" "$target/test"
}
printf 'R33 T16 offline Rust qualification · %s\n' "$version"
run_differential selection differential_selection.py
run_differential source-slice differential_source_slice.py
run_differential context differential_context.py
printf '\n[Suite: composed-draft]\n'
build_and_run "$src/work_citations.rs" "$scratch/composition"
printf '\nPASS: four suites, network-isolated, synthetic evidence only.\n'
