#!/bin/bash
set -euo pipefail
[ "$#" -eq 1 ] || { echo "usage: bash $0 RUSTC" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath -e "$1")"
src="$here/../../../v2/qualification/harness-matching/context_wire.rs"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
unshare -Urn env -i HOME="$tmp" PATH=/usr/bin:/bin:/usr/sbin LC_ALL=C.UTF-8 bash -eu -c '
  test "$(tail -n +3 /proc/net/dev | wc -l)" -eq 1
  grep -q "lo:" /proc/net/dev
  test "$(wc -l < /proc/net/route)" -le 1
  "$1" --edition=2024 "$2" -o "$3/context"
  "$3/context" > "$3/input.jsonl"
  python3 -B "$4/test_local_route.py" "$3/input.jsonl"
  python3 -B "$4/test_model_identity.py" "$3/input.jsonl"
' _ "$rust" "$src" "$tmp" "$here"
