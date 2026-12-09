#!/usr/bin/env bash
# Apply only DOCX-body/textbox source hunks to the tagged WordCraft closure.
# Prepare sources first with prepare.py and 4d175476c6d1f5edc677553509cf88e5178de228.
# "patches" refers to public pinned patches from neilcawse/craft-libs.
set -euo pipefail
tmp_source=$(cd "$1" && pwd)
patches=$(cd "$2" && pwd)
cd "$patches"
shasum -a 256 -c <<'HASHES'
e22aba4efe947a52499d1aa12a08dd0d68ea9927ab67552b588dd98856aec0b3  a32ce64.patch
8b13aa9b8fe60dc988d79816759bd290cac003fec14151fa02af2e423c5e444a  493ba73.patch
a4642e0577ddcfe6174600d7734bd72a0ed790e749a295d871de291a2223c188  e92bc8c.patch
882adfb5250697f227ac672a30b367af98418fcde54f835294a2ea67eff8212e  ddcbd7b.patch
HASHES
cd "$tmp_source"
git apply --include='crates/docx/src/**' "$patches/a32ce64.patch"
git apply --include='crates/docx/src/read/moves.rs' "$patches/493ba73.patch"
git apply --include='crates/docx/src/read.rs' --include='crates/docx/src/read/moves.rs' "$patches/e92bc8c.patch"
git apply --include='crates/docx/src/read/moves.rs' --include='crates/docx/src/read/story/drawing.rs' --include='crates/docx/src/write/story/drawing.rs' "$patches/ddcbd7b.patch"
