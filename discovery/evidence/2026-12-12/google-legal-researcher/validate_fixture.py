"""Check fictional source IDs against an independent oracle; no search API or LLM."""
from pathlib import Path
import re
import unittest

base=Path(__file__).resolve().parent
expected={'REG8-P1','CIR14-P1','CIR14-P2','REG12-P1','REG12-P2'}
corpus={}
for path in sorted((base/'CORPUS').glob('*.txt')):
    for line in path.read_text().splitlines():
        p=re.fullmatch(r'\[([A-Z0-9-]+)\] (.+)',line)
        if p:
            k,v=p.groups()
            if k in corpus: raise ValueError('duplicate anchor')
            corpus[k]=v

def check_anchors(ids):
    if type(ids) is not list or any(type(x) is not str for x in ids):
        return False
    return set(ids)==expected and len(ids)==len(expected) and all(x in corpus for x in ids)

class Checks(unittest.TestCase):
    def test_primary_conflict_and_alternative_have_addressable_text(self):
        for k in expected:
            self.assertTrue(corpus[k])
        self.assertIn('modulo di identificazione valido',corpus['CIR14-P1'])
        self.assertIn('non comporta la visione immediata',corpus['REG12-P2'])
    def test_closed_corpus_has_required_and_decoy_passages(self):
        self.assertEqual(len(corpus),7)
        self.assertIn('non riguarda',corpus['K0-P1'])
        self.assertTrue(check_anchors(list(expected)))
    def test_favorable_only_fails(self):
        self.assertFalse(check_anchors([x for x in expected if not x.startswith('CIR14')]))
    def test_alternative_without_its_limit_fails(self):
        self.assertFalse(check_anchors([x for x in expected if x!='REG12-P2']))
    def test_foreign_decoy_and_duplicates_fail(self):
        for bad in ['K0-P1','fonte-inventata','REG8-P1']:
            self.assertFalse(check_anchors([*expected,bad]))

if __name__=='__main__':
    unittest.main(verbosity=2)
