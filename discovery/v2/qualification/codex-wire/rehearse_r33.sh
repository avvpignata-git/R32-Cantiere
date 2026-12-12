#!/bin/bash
# Laboratory only: four pre-existing offline checks, no Codex account or data.
set -euo pipefail
[ "$#" -eq 2 ] || { echo "usage: bash $0 RUSTC NODE" >&2; exit 2; }
here="$(cd "$(dirname "$0")" && pwd)"
rust="$(realpath -e "$1")" || { echo "Strumento mancante: rustc" >&2; exit 2; }
node="$(realpath -e "$2")" || { echo "Strumento mancante: Node" >&2; exit 2; }
[[ -f "$rust" && -x "$rust" ]] || { echo "Strumento non eseguibile: rustc" >&2; exit 2; }
[[ -f "$node" && -x "$node" ]] || { echo "Strumento non eseguibile: Node" >&2; exit 2; }
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
suite() {
  local label="$1" summary="$2"; shift 2
  if ! "$@" >"$tmp/suite.log" 2>&1; then
    printf 'NON SUPERATO: %s\n' "$label" >&2
    tail -25 "$tmp/suite.log" >&2
    exit 1
  fi
  printf 'OK | %s: %s\n' "$label" "$summary"
}
suite 'Contesto e limiti' 'testo esatto, fonti estranee escluse, obbligatorio mai tagliato.' \
  bash "$here/../harness-matching/qualify_context_wire.sh" "$rust" "$node"
suite 'Regole vigenti' 'la bozza non entra; un risultato superato non viene accettato.' \
  bash "$here/qualify_route_capsule.sh" "$rust"
suite 'Cambio di protocollo' 'due percorsi simulati, stesso incarico, risposta solo nel suo ambito.' \
  bash "$here/qualify_dual_wire.sh" "$rust" "$node"
suite 'Compatibilità Codex' 'l’anteprima di laboratorio precedente rimane invariata.' \
  bash "$here/qualify_plus_preview.sh" "$node" "$rust"
echo 'COLLAUDO OFFLINE SUPERATO | Nessun servizio contattato.'
