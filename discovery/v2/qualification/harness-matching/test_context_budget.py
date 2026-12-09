import unittest
from context_budget import encoded, first_slice


class BudgetTests(unittest.TestCase):
    def test_required_is_never_silently_removed(self):
        required = {"project": "demo-a", "decision": "vincolante"}
        baseline = len(encoded({"required": required, "optional": []}))
        a, cut = first_slice(required, ["supplemento"], baseline)
        self.assertEqual(a["required"], required)
        self.assertEqual(cut["omitted_count"], 1)
        self.assertIsNone(first_slice(required, [], baseline-1)[0])
