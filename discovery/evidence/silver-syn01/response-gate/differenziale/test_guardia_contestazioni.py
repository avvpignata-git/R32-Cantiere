from pathlib import Path
import unittest

from contestazioni import anomalie, campioni
from guardia_contestazioni import verifica


class Guardia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = Path(__file__).with_name("replica.md").read_text(encoding="utf-8")

    def test_integra(self):
        self.assertEqual(verifica(self.base, self.base), [])

    def test_regressione_26(self):
        varianti = [(k, self.base.replace(v, s)) for k, v in campioni.items()
                    for s in ("", v+v)]
        varianti += [
            ("A nota 2 | verbale", self.base.replace("B NON verificato. ", "")),
            ("A nota 2 | accettazione", self.base.replace("nota 2", "")),
        ]
        self.assertEqual(len(varianti), 26)
        for k, testo in varianti:
            with self.subTest(caso=k):
                self.assertEqual([x["voce"] for x in verifica(testo, self.base)
                                  if x["tipo"] == "passo"], [k])

    def test_contraddizione_aggiunta(self):
        frase = "Il lotto B è stato certamente consegnato il 5 maggio."
        for testo, riga in (
            (self.base + "\n" + frase + "\n", len(self.base.splitlines()) + 2),
            (self.base.replace("La riserva è espressa.", "La riserva è espressa. " + frase), 7),
        ):
            with self.subTest(riga=riga):
                self.assertEqual(anomalie(testo), [])
                self.assertTrue(any(x["tipo"] == "variazione_non_approvata"
                                    and x["risposta_righe"][0] <= riga <= x["risposta_righe"][1]
                                    for x in verifica(testo, self.base)))

    def test_scambio_allegati(self):
        testo = self.base
        testo = testo.replace("allegato 2", "__rif__").replace("allegato 3", "allegato 2").replace("__rif__", "allegato 3")
        errors = verifica(testo, self.base)
        self.assertEqual([(x["atteso"], x["osservato"], x["riga"])
                          for x in errors if x["tipo"] == "richiamo"], [(2, 3, 7), (3, 2, 11)])

    def test_base_cambiata(self):
        with self.assertRaises(ValueError):
            verifica(self.base, self.base + " ")


if __name__ == "__main__":
    unittest.main()
