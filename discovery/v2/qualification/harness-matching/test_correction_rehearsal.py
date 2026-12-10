import unittest

from correction_rehearsal import rehearsal
from review_choice_probe import current_binding


class CorrectionRehearsalTests(unittest.TestCase):
    def test_independently_supplied_draft_reenters_review_unapproved(self):
        old, new, after = rehearsal()
        self.assertNotEqual(current_binding(old).document_sha256, current_binding(new).document_sha256)
        self.assertEqual(after.count("Testo identico all’intero estratto"), 2)
        self.assertIn("bozza: non approvata", after)
        self.assertEqual(old["job"].scope.revision, "rev-2")
        self.assertEqual(new["job"].scope.revision, "rev-3")
