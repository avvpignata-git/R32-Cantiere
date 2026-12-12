from pathlib import Path
import re
import unittest

root = Path(__file__).parent
material = (root / "FONTI.md").read_text()
rubric = (root / "CONTROLLO.md").read_text()
q = (root / "QUESITO.md").read_text()


class D1(unittest.TestCase):
    def test_six_unique_anchors(self):
        a = re.findall(r"^\*\*(D1-[TE][1-3])", material, re.M)
        self.assertEqual(len(a), 6)
        self.assertEqual(set(a), {f"D1-{t}{n}" for t in "TE" for n in range(1, 4)})

    def test_rubric_coverage(self):
        for a in re.findall(r"D1-[TE][1-3]", rubric):
            self.assertIn(a, material)
        self.assertEqual(len(set(re.findall(r"D1-[TE][1-3]", rubric))), 6)

    def test_missing_is_not_negative_evidence(self):
        self.assertIn("non è incluso", material)
        self.assertIn("non prova la mancata delega", rubric)
        self.assertNotIn("Ovest", q)

    def test_both_conditions_kept(self):
        self.assertIn("Se la delega copriva Ovest e Q2", rubric)
        self.assertIn("in caso contrario", rubric)
        self.assertIn("non scegliere la tesi finale", q)


if __name__ == "__main__":
    unittest.main()
