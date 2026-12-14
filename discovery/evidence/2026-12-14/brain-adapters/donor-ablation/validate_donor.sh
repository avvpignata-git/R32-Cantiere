#!/usr/bin/env bash
# Pass the pinned, unmodified Infinite Brain OS _system/validate.sh as argument.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
VALIDATOR=${1:?pass verified upstream validate.sh}
F=$(mktemp -d)
trap 'rm -rf -- "$F"' EXIT
mkdir -p "$F/_system" "$F/entities"
cp "$VALIDATOR" "$F/_system/validate.sh"
printf '%s  %s\n' 1f5181c22b4b7aeb5b9d360d114d3cbc009926974ae8752d5163ab0771d3a152 "$F/_system/validate.sh" | sha256sum --check
python3 -IB - "$D/../source/resource.json" "$F/entities/synthetic-source-validator.md" <<'PY'
import json
from pathlib import Path
import sys
data=json.loads(Path(sys.argv[1]).read_text())
Path(sys.argv[2]).write_text(f"""---
id: {data['id']}
type: procedure
namespace: synthetic
lifecycle_state: candidate
summary: {data['identity']}
confidence: candidate
retrieval_class: normal
export_class: internal
---
{data['prescription']}
{data['procedure']}
""")
PY
check() {
  local name=$1 expected=$2 rc=0
  unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 bash "$F/_system/validate.sh" > "$F/$name.log" || rc=$?
  printf '%s: %s\n' "$name" "$rc"
  grep -E 'Checked .* node files|All checks passed|FAILURES|export_class|Validation failed' "$F/$name.log"
  [[ $rc -eq $expected ]]
}
check baseline 0
sed -i 's/Do not present/Do present/' "$F/entities/synthetic-source-validator.md"
check reversed-negation 0
sed -i '/^export_class:/d' "$F/entities/synthetic-source-validator.md"
check absent-metadata 1
grep -Fq "MISSING KEY 'export_class:'" "$F/absent-metadata.log"
