import unittest

from review_dossier_demo import dossier_demo


class ReviewDossierDemoTests(unittest.TestCase):
    def test_from_synthetic_word_to_single_human_review_readout(self):
        out = dossier_demo()
        for sign in ("non approvata", "Testo non identico", "compare la data",
                     "manca la data", "decisione umana necessaria",
                     "ricerca: favorevole", "revisione: contrario"):
            self.assertIn(sign, out)
