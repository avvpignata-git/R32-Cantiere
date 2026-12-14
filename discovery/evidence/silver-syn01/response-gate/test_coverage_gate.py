from pathlib import Path
import tempfile
import unittest

from coverage_gate import check


class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.replica = Path("replica.md").read_text(encoding="utf-8")

    def reject(self, old, new, *expected):
        self.assertEqual(self.replica.count(old), 1)
        with tempfile.TemporaryDirectory() as d:
            variant = Path(d) / "replica-controllo.md"
            variant.write_text(self.replica.replace(old, new, 1), encoding="utf-8")
            self.assertEqual([x["id"] for x in check(variant.read_text(encoding="utf-8"))],
                             list(expected))

    def test_replica_intact(self):
        self.assertEqual(check(self.replica), [])

    def test_omit_note(self):
        self.reject(", invocato nell’atto A, nota 2, per sostenere l’accettazione senza riserve di entrambi i lotti,", "", "A-NOTA-2")

    def test_omit_adverse_evidence(self):
        self.reject("Il server ha tuttavia respinto il messaggio quel giorno (allegato 3). Manca dunque la prova che la denuncia sia pervenuta al fornitore il 6 maggio. ", "", "CONTRARIA-RECAPITO")

    def test_omit_quoted_clause(self):
        self.reject(" Riserva sul lotto B.»", "»", "VIRG-VERBALE")

    def test_negation_or_case_changed(self):
        for changed in ("verificato", "non verificato"):
            self.reject("NON verificato", changed, "VIRG-VERBALE")

    def test_claims_lost(self):
        for phrase, keys in (
            ("atto A, § 1, e atto B, § 2", ("A-1-IMPORTO", "B-2-IMPORTO")),
            ("Resta da dimostrare che anche B sia giunto a destinazione", ("A-1-CONSEGNA",)),
            ("smentisce l’atto B, § 1", ("B-1-ACCONTO",)),
            ("prima contestazione risalga al 15 maggio (atto B, § 2)", ("B-2-CONTESTAZIONE",)),
        ):
            with self.subTest(phrase=phrase):
                self.reject(phrase, "", *keys)

    def test_omit_second_quote(self):
        self.reject("«Acconto ordine 17»", "Acconto ordine 17", "VIRG-ACCONTO")


if __name__ == "__main__":
    unittest.main()
