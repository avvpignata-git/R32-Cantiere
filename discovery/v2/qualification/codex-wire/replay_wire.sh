#!/bin/bash
set -euo pipefail
[ "$#" -eq 1 ]
here="$(cd "$(dirname "$0")" && pwd)"
node="$(realpath "$1")"
cd "$here"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C "$node" --test wire.test.mjs
