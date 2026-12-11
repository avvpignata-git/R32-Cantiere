#!/bin/bash
set -euo pipefail
if [ "$#" -ne 2 ]; then
    printf '%s\n' 'usage: bash qualify_shortlist.sh <craft-libs clone> <rustc>' >&2
    exit 2
fi
root="$(cd "$(dirname "$0")" && pwd)"
donor="$(cd "$1" && pwd)"
rustc="$(realpath "$2")"
for suite in   craft-xml-lexical/qualify_xml_lexical.sh   craft-opc-names/qualify_opc_names.sh   craft-sqlite/qualify_craft_sqlite.sh
do
    printf '\n== %s ==\n' "$suite"
    bash "$root/$suite" "$donor" "$rustc"
done
