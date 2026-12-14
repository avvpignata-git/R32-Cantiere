"""Regression gate for the pinned synthetic replica, not a legal evaluator."""
import json
import re
import sys
from pathlib import Path

RULES = (
    ("A-1-IMPORTO", "Atto-A.txt § 1", "intro",
     ("pagamento di euro 12.000 per entrambi i lotti", "atto A, § 1")),
    ("A-1-CONSEGNA", "Atto-A.txt § 1", "Consegna e riserva",
     ("5 maggio la consegna di entrambi i lotti", "partenza in quella data",
      "Resta da dimostrare che anche B sia giunto a destinazione")),
    ("A-NOTA-2", "Atto-A.txt nota 2 → Allegato-4.txt riga 1", "Consegna e riserva",
     ("atto A, nota 2", "accettazione senza riserve di entrambi i lotti",
      "allegato 4, riga 1", "La riserva è espressa.")),
    ("B-1-ACCONTO", "Atto-B.txt § 1 → D2.txt", "Acconto e importo residuo",
     ("smentisce l’atto B, § 1", "accreditata la somma di euro 2.000")),
    ("B-2-CONTESTAZIONE", "Atto-B.txt § 2", "Data della contestazione",
     ("prima contestazione risalga al 15 maggio (atto B, § 2)", "riserva del 5 maggio")),
    ("B-2-IMPORTO", "Atto-B.txt § 2", "intro",
     ("pagamento di euro 12.000 per entrambi i lotti", "atto B, § 2")),
    ("CONTRARIA-RECAPITO", "Allegato-3.txt riga 1", "Data della contestazione",
     ("Il server ha tuttavia respinto il messaggio quel giorno (allegato 3).",
      "Manca dunque la prova che la denuncia sia pervenuta al fornitore il 6 maggio.")),
)
QUOTES = (
    ("VIRG-VERBALE", "Allegato-4.txt riga 1", "Consegna e riserva",
     "Ricevuto A. B NON verificato. Riserva sul lotto B."),
    ("VIRG-ACCONTO", "D2.txt riga 1", "Acconto e importo residuo",
     "Acconto ordine 17"),
)


def check(answer):
    chunks = re.split(r"^## (.+)$", answer, flags=re.MULTILINE)
    sections = {"intro": chunks[0]}
    for heading, body in zip(chunks[1::2], chunks[2::2], strict=True):
        if heading in sections:
            return [{"id": "FORMATO", "origine": heading, "difetto": "sezione duplicata"}]
        sections[heading] = body
    missing = []
    for key, origin, section, pieces in RULES:
        if not all(text in sections.get(section, "") for text in pieces):
            missing.append({"id": key, "origine": origin, "difetto": "riscontro mancante"})
    for key, origin, section, literal in QUOTES:
        if sections.get(section, "").count("«" + literal + "»") != 1:
            missing.append({"id": key, "origine": origin, "difetto": "virgolettato non integro"})
    return missing


if __name__ == "__main__":
    defects = check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps({"accettabile_nel_banco": not defects, "difetti": defects}, ensure_ascii=False))
    sys.exit(bool(defects))
