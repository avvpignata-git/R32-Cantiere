#!/bin/sh
# Initial offline entry point: Rust draft/citation/context composition.
# Requires Linux user/network namespaces and a local rustc binary.
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
rustc=${RUSTC:-$(command -v rustc)}
case "$rustc" in /*) ;; *) echo 'RUSTC must be an absolute path' >&2; exit 2 ;; esac
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
isolate() { unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C "$@"; }
isolate "$rustc" --version
isolate "$rustc" --edition=2021 -O --test "$src/work_citations.rs" -o "$scratch/composition"
isolate "$scratch/composition" --test-threads=1
