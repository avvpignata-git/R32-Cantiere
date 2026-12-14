#!/usr/bin/env bash
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$D/../../../../../.." && pwd)
F=$(mktemp -d)
trap 'rm -rf -- "$F"' EXIT
(cd "$F"; python3 -IB "$ROOT/discovery/v2/qualification/docx-source/make_fixture.py" revisions.docx)
python3 -IB "$ROOT/discovery/v2/qualification/pdf-citation/fixture.py" "$F/source.pdf"
cp "$D/../../../word-pdf-provenance/word.log" "$F/word.log"
cp "$ROOT/discovery/evidence/2026-12-12/pdf-citation/RESULTS.tsv" "$F/pdf.tsv"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -B "$D/../export_fixture.py" "$F" "$F/stage"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -B "$D/verify.py" "$F/stage/word-nota/r33-lab/pendenza.json" "$F"
