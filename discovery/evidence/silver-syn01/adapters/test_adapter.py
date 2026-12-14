import os
from pathlib import Path
import tempfile
import unittest

from adapter import AGENT, CASE, GOOGLE, REVISION, canonical, render, verify


class Adapters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["SILVER_INPUT"])
        cls.body = canonical(cls.root, CASE, REVISION)

    def test_roundtrip(self):
        files = render(self.body)
        self.assertEqual(render(self.body), files)
        self.assertEqual(verify(self.body, files), (self.body, self.body))

    def test_truncation_or_rewording_in_either_format(self):
        for name in (AGENT, GOOGLE):
            for old, new in (
                (b"Conserva conclusioni e originali.", b"Conserva originali."),
                (b"Se manca una fonte sospendi il relativo confronto.",
                 b"Se manca una fonte continua il relativo confronto."),
                (b"proposta distinta", b"proposta"),
            ):
                with self.subTest(format=name, mutation=new):
                    files = render(self.body)
                    files[name] = files[name].replace(old, new)
                    with self.assertRaises(ValueError):
                        verify(self.body, files)

    def test_both_agree_but_share_wrong_instruction(self):
        wrong = self.body.replace(b"sospendi", b"continua")
        with self.assertRaises(ValueError):
            verify(self.body, render(wrong))

    def test_wrong_scope_rejected_even_with_same_request(self):
        with self.assertRaises(ValueError):
            canonical(self.root, "SYN-02", REVISION)

    def test_wrong_revision_rejected_even_with_same_request(self):
        with self.assertRaises(ValueError):
            canonical(self.root, CASE, "0" * 40)

    def test_missing_and_changed_method(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(FileNotFoundError):
                canonical(root, CASE, REVISION)
            (root / "Metodo").mkdir()
            (root / "Metodo" / "Richiesta.txt").write_bytes(self.body + b" ")
            with self.assertRaises(ValueError):
                canonical(root, CASE, REVISION)

    def test_extra_file_rejected(self):
        files = render(self.body)
        files["state.json"] = b"{}"
        with self.assertRaises(ValueError):
            verify(self.body, files)


if __name__ == "__main__":
    unittest.main()
