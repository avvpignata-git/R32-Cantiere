import unittest
from identity_boundary import carry_decisions


class BoundaryTests(unittest.TestCase):
    def test_exact_id_survives_reordering(self):
        for other in (["d2","d1"], ["d1","d2"]):
            self.assertEqual(carry_decisions(["d1","d2"],other)["exact"],["d1","d2"])

    def test_duplicate_id_cannot_be_chosen_by_order(self):
        self.assertEqual(carry_decisions(["d1"],["d1","d1"]),
                         {"exact":[], "ambiguous":["d1"], "missing":[]})

    def test_other_ids_do_not_replace_missing_decision(self):
        self.assertEqual(carry_decisions(["d1"],["d2"]),
                         {"exact":[], "ambiguous":[], "missing":["d1"]})
