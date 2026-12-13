#!/usr/bin/env python3
"""Compare provenance in the existing synthetic Word/PDF probe outputs."""
import hashlib
import json
from pathlib import Path
import sys
import unittest

word = Path(sys.argv.pop(1)).read_text(encoding="utf-8")
pdf_file = Path(sys.argv.pop(1)).read_bytes()
assert hashlib.sha1(f"blob {len(pdf_file)}\0".encode()+pdf_file).hexdigest() == "037dd7c9612e28f7d47190c1f6e26c8bade0609c"
pdf = pdf_file.decode()
PHRASE="quindici giorni"
rows=[]
for line in word.splitlines():
    if not line.startswith("R33_STORY "): continue
    origin, text = line.removeprefix("R33_STORY ").split("\t")
    if PHRASE not in text: continue
    raw=text.encode()
    start=raw.index(PHRASE.encode())
    rows.append({"document":"fixture-word","layout":"docx-utf8-bytes","origin":origin,
                 "start":start,"end":start+len(PHRASE.encode()),"literal":PHRASE})
for line in pdf.splitlines():
    if not line.startswith("SPAN\t"): continue
    _, page, span, text=line.split("\t")
    start,end=map(int,span.split(".."))
    rows.append({"document":"source-pdf","layout":"pdf-glyphs","origin":int(page),
                 "start":start,"end":end,"literal":text})

def identity(row):
    # Deliberately only coordinates, not a production ID or full source identity.
    return tuple(row[k] for k in ("document","layout","origin","start","end"))

class Convergence(unittest.TestCase):
    def test_same_phrase_remains_four_attestable_origins_in_banks(self):
        self.assertIn("7 passed",word)
        self.assertEqual(len(rows),4)
        self.assertEqual({row["literal"] for row in rows},{PHRASE})
        self.assertEqual(len(set(map(identity,rows))),4)
    def test_pdf_matching_span_still_needs_page(self):
        pages=[r for r in rows if r["layout"]=="pdf-glyphs"]
        self.assertEqual({(r["start"],r["end"]) for r in pages},{(18,33)})
        self.assertEqual({r["origin"] for r in pages},{1,2})
    def test_word_intervals_apply_to_different_projected_stories(self):
        stories=[r for r in rows if r["layout"]=="docx-utf8-bytes"]
        self.assertEqual({r["origin"] for r in stories},{"body/0/after","body/0/linked-footnote/0"})
        self.assertIn("R33_STORY body/0/before\tIl termine è di trenta giorni",word)
        self.assertEqual({r["start"] for r in stories},{0,17})
    def test_roundtrip_does_not_replace_typed_coordinates_with_wording(self):
        self.assertEqual(set(map(identity,rows)),set(map(identity,json.loads(json.dumps(rows)))))

if __name__=="__main__":
    unittest.main()
