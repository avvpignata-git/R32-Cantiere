from dataclasses import replace
import unittest

from specialist_review import Opinion, ReviewScope, compare_opinions


class SpecialistReviewTests(unittest.TestCase):
    def test_conflicting_opinions_preserved_without_approval(self):
        scope = ReviewScope("demo-a", "control-source", "rev-2")
        a = Opinion(scope, "research", "support", "La fonte sostiene la proposta.")
        b = Opinion(scope, "review", "object", "Manca un passaggio della motivazione.")
        out = compare_opinions(scope, ("research", "review"), a, b)
        self.assertEqual(out["status"], "needs-human-review")
        self.assertTrue(out["disagreement"])
        self.assertEqual(out["opinions"], (a, b))
        self.assertNotIn("approved", out)
        with self.assertRaises(ValueError):
            compare_opinions(scope, ("research", "review"), a, replace(b, role="research"))
