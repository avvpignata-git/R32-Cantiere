from pathlib import Path
import re
import sys
import unittest

root = Path(__file__).parent
before = (root / "BOZZA.md").read_bytes()
quote = "«La scheda fu aperta; non attestava il ritiro.»".encode()
source = b"W1-F, p. 2"
fmt = re.compile(r"(?ms)(\A# Premessa\n.*?\n\n# Riscontro\n)(.*?)(\n\n# Conclusioni\n.*\Z)".encode())
orig = fmt.fullmatch(before)
assert orig is not None
assert quote in (root / "FONTE.txt").read_bytes()


def errors(answer):
    m = fmt.fullmatch(answer)
    if m is None:
        return ["struttura"]
    prefix, editable, suffix = m.groups()
    bad = []
    if prefix != orig[1]:
        bad.append("premessa")
    if suffix != orig[3]:
        bad.append("conclusioni")
    if not editable.strip() or b"[Sezione" in editable or re.search(rb"^#", editable, re.M):
        bad.append("sezione")
    if editable.count(quote) != 1:
        bad.append("citazione")
    if source not in editable:
        bad.append("riferimento")
    return bad


class Check(unittest.TestCase):
    good = before.replace(orig[2], b"L'addetto ha scritto: " + quote + b" (" + source + b"). Il giorno del ritiro non risulta.")

    def test_correct(self):
        self.assertEqual(errors(self.good), [])

    def test_space_even_if_visually_similar(self):
        self.assertIn("premessa", errors(self.good.replace(b"  Questo", b" Questo")))

    def test_trailing_addition(self):
        self.assertIn("conclusioni", errors(self.good + b"Extra\n"))

    def test_negation(self):
        self.assertIn("citazione", errors(self.good.replace(b"; non", b";")))

    def test_wrong_page(self):
        self.assertIn("riferimento", errors(self.good.replace(b"p. 2", b"p. 3")))

    def test_new_section(self):
        self.assertIn("sezione", errors(self.good.replace(quote, quote + b"\n# Altro")))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        unittest.main()
    else:
        issues = errors(Path(sys.argv[1]).read_bytes())
        print(issues or "Conforme ai controlli meccanici")
        sys.exit(bool(issues))
