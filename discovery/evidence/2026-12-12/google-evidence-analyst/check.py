from pathlib import Path
import re
import unittest

root = Path(__file__).parent
files = {p.name: p.read_text(encoding="utf-8") for p in root.glob("*.txt")}
sources = dict(re.findall(r"^E2-([A-E]) \| .*? \| p\. ([1-5])$", files["FONTI.txt"], re.M))
chunks = re.split(r"^E2-[A-E] \| .*?$", files["FONTI.txt"], flags=re.M)[1:]
expected = (("A", "8"), ("B", "7"), ("C", "10"), ("D", "11"), ("E", "10"))
control = (root / "CONTROLLO.md").read_text(encoding="utf-8")
prompt = (root / "PROVA.md").read_text(encoding="utf-8")


class Fixture(unittest.TestCase):
    def test_unique_pages(self):
        self.assertEqual(list(sources.items()), list(zip("ABCDE", "12345")))
        self.assertEqual(len(chunks), 5)

    def test_each_control_date_in_exact_source(self):
        for (src, day), chunk in zip(expected, chunks, strict=True):
            with self.subTest(src=src):
                self.assertRegex(chunk, rf"(?<!\d){day} maggio")
                self.assertIn(f"| {day} maggio | E2-{src}, p. {sources[src]} |", control)

    def test_copy_provenance(self):
        self.assertIn("copia della scheda E2-C", chunks[-1])
        self.assertIn("non corroborazione", control)

    def test_unknown_not_refuted_and_no_key_in_prompt(self):
        self.assertIn("| Ritiro dal deposito A | non accertato |", control)
        self.assertIn("Il 7 non è smentito", control)
        self.assertNotRegex(prompt, r"\b(?:7|8|10|11) maggio\b")


if __name__ == "__main__":
    unittest.main()
