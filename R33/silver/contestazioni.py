"""Regressione testuale della sola replica SYN-01. Nessun giudizio semantico."""
from pathlib import Path
import unittest
from syn01 import fonti

campioni = {
    "A §1 e B §2 | domanda": "euro 12.000 per entrambi i lotti (atto A, § 1, e atto B, § 2)",
    "A §1 | consegna": "Resta da dimostrare che anche B sia giunto a destinazione.",
    "A §1 | prova contraria": "Il registro delle spedizioni (allegato 2) ne attesta la partenza in quella data.",
    "A nota 2 | accettazione": "invocato nell’atto A, nota 2, per sostenere l’accettazione senza riserve di entrambi i lotti",
    "A nota 2 | verbale": "«" + fonti["Allegato-4"].split(". ",1)[1] + "»",
    "B §1 | accredito": "Il 3 maggio risulta accreditata la somma di euro 2.000",
    "B §1 | causale": "«" + fonti["D2"].split("«")[1][:-1],
    "B §2 | data": "la prima contestazione risalga al 15 maggio (atto B, § 2) trascura la riserva del 5 maggio",
    "B §2 | denuncia": "il cliente conferma la ricezione di A e denuncia specificamente la mancanza di B.",
    "B §2 | prova contraria": "Il server ha tuttavia respinto il messaggio quel giorno (allegato 3).",
    "B §2 | saldo": "detratto l’acconto residuerebbero euro 10.000.",
    "B §2 | imputazione": "Solo imputando l’intero acconto ad A il residuo per tale lotto ammonterebbe a euro 5.000.",
}

def anomalie(testo):
    return [k for k,v in campioni.items() if testo.count(v) != 1]

class Controllo(unittest.TestCase):
    def test_replica(self):
        testo = Path(__file__).with_name("replica.md").read_text(encoding="utf8")
        self.assertEqual(anomalie(testo), [])
        for k,v in campioni.items():
            for sostituto in ("", v+v):
                with self.subTest(voce=k, duplicata=bool(sostituto)):
                    self.assertEqual(anomalie(testo.replace(v,sostituto)), [k])
        self.assertEqual(anomalie(testo.replace("B NON verificato. ", "")), ["A nota 2 | verbale"])
        self.assertEqual(anomalie(testo.replace("nota 2", "")), ["A nota 2 | accettazione"])

if __name__ == "__main__":
    unittest.main()
