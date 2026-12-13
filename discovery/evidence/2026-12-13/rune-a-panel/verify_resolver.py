from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from resolve import BINDINGS, resolve

fixtures = Path(sys.argv.pop(1))


class ResolverTest(unittest.TestCase):
    def get(self, source, root=fixtures, practice="fittizia", revision="r1"):
        return resolve(root, practice, revision, source)

    def test_exact_origins(self):
        rows = [self.get(x) for x in ("word-corpo", "word-nota", "pdf-1", "pdf-2")]
        self.assertEqual({r["literal"] for r in rows}, {"quindici giorni"})
        self.assertEqual([(r["locus"]["start"], r["locus"]["end"]) for r in rows],
                         [(17,32),(0,15),(18,33),(18,33)])
        self.assertEqual([r["locus"]["story"] for r in rows[:2]],
                         ["body/0/after","body/0/linked-footnote/0"])
        self.assertEqual([r["locus"]["page"] for r in rows[2:]],[1,2])
        self.assertEqual(len({r["extractor"] for r in rows}), 2)

    def test_method_is_separate_and_literal(self):
        row=self.get("word-nota")
        self.assertEqual(row["literal"],"quindici giorni")
        self.assertEqual(row["method"], {"revision":"m1","section":"Introduzione",
            "instruction":"Non modificare la sezione approvata."})

    def test_scope_and_unknown_ids(self):
        for practice, rev, source in [("estranea","r1","word-nota"),
                                      ("fittizia","r2","word-nota"),("fittizia","r1","pdf-3")]:
            with self.assertRaises(ValueError):
                self.get(source, practice=practice, revision=rev)

    def test_original_or_projection_changed(self):
        for document, source in [("word","word-nota"),("pdf","pdf-2")]:
            for i in [0,2]:
                with tempfile.TemporaryDirectory() as tmp:
                    root=Path(tmp)
                    for name in BINDINGS[document][::2][:2]:
                        shutil.copyfile(fixtures/name,root/name)
                    path=root/BINDINGS[document][i]
                    path.write_bytes(path.read_bytes()+b"\n")
                    with self.assertRaisesRegex(ValueError,"impronta"):
                        self.get(source,root=root)


if __name__ == "__main__":
    unittest.main()
