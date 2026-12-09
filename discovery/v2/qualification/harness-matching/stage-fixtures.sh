#!/bin/sh
set -eu
REA=$1
CRAFT=$2
test "$(git -C "$REA" rev-parse FETCH_HEAD)" = 3c32c85c816da6833be62abdc0978d4b04b92879
test "$(git -C "$CRAFT" rev-parse FETCH_HEAD)" = 214a5491f50eb2a5af3cb026bff88ed71fb0d979
mkdir -p rea
git -C "$REA" archive FETCH_HEAD \
 src/domain/javascript/javascriptApplicationVersionKeys.ts \
 src/domain/javascript/javascriptNativeExportFacts.ts \
 src/domain/javascript/javascriptApplicationEndpointCorrespondence.ts \
 src/domain/appendToMapList.ts src/domain/unicodeCodePointOrder.ts \
 src/domain/comparisonSemantics.ts src/domain/canonicalDigest.ts src/kernel/sha256Hex.ts \
 LICENSE | tar -xf - -C rea
git -C "$CRAFT" show FETCH_HEAD:crates/analysis/src/js_compare.rs > js_compare.upstream.rs
python3 -B extract-craft.py
