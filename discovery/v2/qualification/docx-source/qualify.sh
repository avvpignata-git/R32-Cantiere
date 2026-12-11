#!/bin/bash
set -euo pipefail
[ "$#" -eq 4 ] || { echo "usage: bash $0 DONOR_GIT CARGO_EXE RUSTC_EXE CACHE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
donor="$(realpath "$1")"
cargo="$(realpath "$2")"
rust="$(realpath "$3")"
cache="$(realpath "$4")"
pin=4d175476c6d1f5edc677553509cf88e5178de228
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
mkdir "$tmp/home"
python3 "$here/../docx-moves/prepare.py" "$donor" "$tmp/reduced" "$pin"
(cd "$here" && echo '2bfbd36a2a3fe06f49c29a51813aac17be1d9f4d7db197f29c83fac19857dfe3  lab.lock' | sha256sum -c -)
cp "$here/lab.lock" "$tmp/reduced/Cargo.lock"
mkdir -p "$tmp/reduced/crates/docx/tests/support"
cp "$here/read_stories.rs" "$tmp/reduced/crates/docx/tests/r33_read_stories.rs"
cp "$here/story_anchor.rs" "$tmp/reduced/crates/docx/tests/support/"
cp "$here/../harness-matching/source_slice.rs" "$tmp/reduced/crates/docx/tests/support/"
cd "$tmp/reduced"
unshare -Urn env -i HOME="$tmp/home" PATH="$(dirname "$rust"):/usr/bin:/bin" LC_ALL=C.UTF-8 \
  CARGO_HOME="$cache" RUSTC="$rust" R33_DOCX_FIXTURE="$tmp/sample.docx" bash -eu -o pipefail -c '
    python3 "$2/make_fixture.py" "$R33_DOCX_FIXTURE" > "$3/oracle.txt"
    "$1" test -p craft-docx --locked --offline --test r33_read_stories -- --nocapture > "$3/donor.txt"
    grep -E "^test (story_anchor::|report_stories_from)|^test result:" "$3/donor.txt"
    python3 "$2/compare_stories.py" "$3/oracle.txt" "$3/donor.txt"
  ' _ "$cargo" "$here" "$tmp"
