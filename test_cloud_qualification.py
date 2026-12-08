import unittest

from cloud_qualification import sum_of_squares


class SumOfSquaresTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(sum_of_squares([]), 0)

    def test_positive_integers_and_duplicates(self):
        self.assertEqual(sum_of_squares([2, 2, 3]), 17)

    def test_negative_integers_and_zero(self):
        self.assertEqual(sum_of_squares([-4, 0, 3]), 25)
