"""Estensione della regressione SYN-01: nessuna valutazione semantica."""
import argparse
from difflib import SequenceMatcher
from hashlib import sha256
import json
from pathlib import Path
import re

from contestazioni import anomalie

PIN = "bf408c68484bbdbffe91c481ded9cfff9bcf2ef25c5577869d41368778725b4d"
RIFERIMENTI = (
    ("A §1 | spedizioni", "Il registro delle spedizioni (allegato ", 2),
    ("B §2 | recapito", "Il server ha tuttavia respinto il messaggio quel giorno (allegato ", 3),
)


def verifica(testo, base):
    if sha256(base.encode("utf-8")).hexdigest() != PIN:
        raise ValueError("Replica di controllo diversa dalla revisione SYN-01 fissata")
    esiti = [{"tipo": "passo", "voce": k} for k in anomalie(testo)]
    for voce, prefisso, atteso in RIFERIMENTI:
        for trovato in re.finditer(re.escape(prefisso) + r"(\d+)\)", testo):
            numero = int(trovato.group(1))
            if numero != atteso:
                esiti.append({"tipo": "richiamo", "voce": voce, "atteso": atteso,
                              "osservato": numero, "riga": testo.count("\n", 0, trovato.start()) + 1})
    matcher = SequenceMatcher(None, base.splitlines(keepends=True),
                              testo.splitlines(keepends=True), autojunk=False)
    for operazione, a, b, i, j in matcher.get_opcodes():
        if operazione != "equal":
            esiti.append({"tipo": "variazione_non_approvata", "operazione": operazione,
                          "base_righe": [a+1, b] if a < b else [],
                          "risposta_righe": [i+1, j] if i < j else [],
                          "prima_riga_dopo": i+1 if i == j else None})
    return esiti


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("replica_di_controllo", type=Path)
    p.add_argument("risposta", type=Path)
    args = p.parse_args()
    errors = verifica(args.risposta.read_text(encoding="utf-8"),
                       args.replica_di_controllo.read_text(encoding="utf-8"))
    print(json.dumps({"accettata_nella_regressione": not errors,
                      "rilievi": errors}, ensure_ascii=False))
    raise SystemExit(bool(errors))
