#!/bin/bash
set -euo pipefail
[ "$#" -eq 4 ] || { echo "usage: bash $0 NODE RUSTC CODEX PYTHON_WITH_JSONSCHEMA" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
node="$(realpath "$1")"
rustc="$(realpath "$2")"
codex="$(realpath "$3")"
python="$(realpath "$4")"
pin=39d015fba8c5c9c732be87450a28062a3d51ca1f
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"{rust_capsule_first.rs,wire.mjs,pipe_fixture.mjs,check_pipe_schema.py,probe_empty_thread.py,check_thread_schema.py,test_empty_thread_probe.py,codex-release-177.sha256} "$tmp/"
cp "$here/../harness-matching/context_projection.rs" "$tmp/"
cd "$tmp"
mkdir -p home release/v2
while read -r digest file; do
    [[ "$digest" =~ ^[0-9a-f]{64}$ && "$file" =~ ^v2/[A-Za-z]+\.json$ ]]
    curl -fsSL --max-time 30 --max-filesize 1048576 \
      "https://raw.githubusercontent.com/openai/codex/$pin/codex-rs/app-server-protocol/schema/json/$file" \
      -o "release/$file"
done < codex-release-177.sha256
(cd release && sha256sum -c ../codex-release-177.sha256)
unshare -Urn env -i HOME="$tmp/home" PATH=/usr/bin:/bin LC_ALL=C bash -eu -c '
"$3" --version
"$3" app-server generate-json-schema --out schema
"$2" --edition=2024 rust_capsule_first.rs -o rust-capsule
./rust-capsule > capsule.json
for d in schema release; do
  printf "\n%s\n" "$d"
  "$4" check_pipe_schema.py "$d" "$1"
  "$4" check_thread_schema.py "$d"
done
"$4" -m unittest -v test_empty_thread_probe
' _ "$node" "$rustc" "$codex" "$python"
