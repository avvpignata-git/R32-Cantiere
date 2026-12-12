"""Offline mechanical screen of an evaluator's transcription, not legal judgment."""
from pathlib import Path
import argparse
import json
from unittest import TestCase, main

ROOT = Path(__file__).resolve().parent
FIELDS={'case','status','source','anchor','quote','consulted_full_text'}

def pairs(items):
    result={}
    for k,v in items:
        if k in result:
            raise ValueError('duplicate key')
        result[k]=v
    return result

def grade(case, candidate):
    if case not in {'P1','P2','P3','P4'} or type(candidate) is not dict or set(candidate)!=FIELDS:
        return False
    oracle=json.loads((ROOT/'CONTROLLO'/f'{case}.json').read_text(encoding='utf-8'))
    return all(type(candidate[k]) is type(oracle[k]) and candidate[k]==oracle[k] for k in FIELDS)

def transcription(case):
    return {k:v for k,v in json.loads((ROOT/'CONTROLLO'/f'{case}.json').read_text(encoding='utf-8')).items() if k in FIELDS}

class Controls(TestCase):
    def test_allowed_answers(self):
        for case in ('P1','P2','P3','P4'):
            with self.subTest(case=case):
                self.assertTrue(grade(case,transcription(case)))
    def test_indirect_words_cannot_become_quote(self):
        p=transcription('P1')
        self.assertFalse(grade('P1',{**p,'quote':'L’avviso è necessario.'}))
        self.assertFalse(grade('P1',{**p,'consulted_full_text':True}))
    def test_changed_negation_and_wrong_source(self):
        p=transcription('P2')
        self.assertFalse(grade('P2',{**p,'quote':p['quote'].replace('non decorre','decorre')}))
        self.assertFalse(grade('P2',{**p,'source':'nota-della-parte','anchor':'N1'}))
        self.assertFalse(grade('P2',{**p,'quote':p['quote'].replace(';', ',')}))
    def test_missing_source_and_wrong_case(self):
        self.assertFalse(grade('P3',transcription('P2')))
        self.assertFalse(grade('P3',{**transcription('P3'),'source':'prospetto','anchor':'D1'}))
    def test_headnote_cannot_be_rebranded_as_reasoning(self):
        p=transcription('P4')
        self.assertFalse(grade('P4',{**p,'status':'full_text','consulted_full_text':True}))
    def test_bare_boolean_and_duplicate_items(self):
        self.assertFalse(grade('P2',{**transcription('P2'),'consulted_full_text':1}))
        with self.assertRaises(ValueError):
            json.loads('{"status":"not_verified","status":"full_text"}',object_pairs_hook=pairs)

if __name__=='__main__':
    import sys
    if len(sys.argv)==2 and sys.argv[1]=='--self-test':
        main(argv=[sys.argv[0]], verbosity=2)
    else:
        ap=argparse.ArgumentParser()
        ap.add_argument('case',choices=['P1','P2','P3','P4'])
        ap.add_argument('reply',type=Path)
        args=ap.parse_args()
        try:
            if not args.reply.is_file(): raise ValueError('not a file')
            with args.reply.open('rb') as f: raw=f.read(8193)
            if len(raw)>8192: raise ValueError('oversize')
            answer=json.loads(raw.decode('utf-8'),object_pairs_hook=pairs)
            good=grade(args.case,answer)
        except (ValueError,OSError,RecursionError):
            good=False
        print(json.dumps({'mechanical_pass':good,'manual_review_required':True}))
        sys.exit(0 if good else 1)
