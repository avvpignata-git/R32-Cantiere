#!/usr/bin/env bash
# Public source acquisition only. prepare_port.sh verifies pinned SHA-256 values.
set -euo pipefail
mkdir -p "$1"; cd "$1"
for pin in a32ce64e29e5f5f3748ceef7644f4c0c9b28ad7c 493ba730b8cc73e1699340e709c8e13bf61fccb6 e92bc8cbafedc037a54824acfa495bf5a3075a08 ddcbd7bbed5162b0023666c29d06c2b5d0d82a82; do
  curl -fsSL "https://github.com/neilcawse/craft-libs/commit/$pin.patch" -o "${pin:0:7}.patch"
done
