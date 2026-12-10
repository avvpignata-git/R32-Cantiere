from hashlib import sha256
import unittest

from review_choice_probe import ReviewChoice, verify_choice
from review_dossier_demo import dossier_demo


class ReviewChoiceProbeTests(unittest.TestCase):
    def test_receipt_only_matches_the_reviewed_dossier(self):
        dossier = dossier_demo()
        record = ReviewChoice(sha256(dossier.encode()).hexdigest(), "return-for-edit")
        self.assertEqual(verify_choice(dossier, record), "return-for-edit")
        with self.assertRaisesRegex(ValueError, "dossier changed"):
            verify_choice(dossier.replace("manca", "compare", 1), record)
