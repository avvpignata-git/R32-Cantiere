#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
    printf 'Usage: %s /path/to/official-antigravity-linux-amd64.tar.gz\n' "$0" >&2
    exit 2
fi
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
cp -- "$1" "$scratch/agy.tar.gz"
digest=10e4b681c388e020d56f25e07c1838d5dee2a23a57b2cd36bc354c02a58d212b6cbc3b0b7e713c8acd697ac1e74317abbd60aeebb6351ae21c3a158c7ecef8be
printf '%s  %s\n' "$digest" "$scratch/agy.tar.gz" | sha512sum -c
tar -xOzf "$scratch/agy.tar.gz" antigravity > "$scratch/antigravity"
chmod 700 "$scratch/antigravity"
python3 "$root/probe_antigravity_offline.py" "$scratch/antigravity"
python3 "$root/probe_codex_offline.py"
python3 "$root/test_quota.py"
