import unittest

from inventory_comparison import compare


class InventoryComparisonTest(unittest.TestCase):
    def test_comparison_retains_versions_and_source_order(self):
        left = ("fixture-a", [("lib-a", "1"), ("lib-a", None), ("lib-b", "1")])
        right = ("fixture-b", [("lib-a", "2"), ("lib-a", " "), ("lib-b", "1")])
        result = compare(left, right, limit=1)
        self.assertEqual(result["sources"], ("fixture-a", "fixture-b"))
        self.assertEqual(result["changes"], [("lib-a", ("1",), ("2",))])
        self.assertEqual(result["total"], 1)
        self.assertFalse(result["truncated"])

    def test_limit_preserves_total_and_deterministic_order(self):
        left = ("fixture-a", [("z", "1"), ("a", "1")])
        right = ("fixture-b", [])
        result = compare(left, right, limit=1)
        self.assertEqual(result["changes"], [("a", ("1",), None)])
        self.assertEqual(result["total"], 2)
        self.assertTrue(result["truncated"])

    def test_missing_source_is_rejected(self):
        with self.assertRaises(ValueError):
            compare(("fixture-a", []), (" ", []), limit=1)

    def test_zero_limit_still_counts_all_differences(self):
        left = ("fixture-a", [("a", "1"), ("b", None)])
        right = ("fixture-b", [("b", " "), ("c", "2")])
        result = compare(left, right, limit=0)
        self.assertEqual(result["changes"], [])
        self.assertEqual(result["total"], 2)
        self.assertTrue(result["truncated"])
