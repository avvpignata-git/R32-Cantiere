import unittest, tempfile, shutil, json
from pathlib import Path
import syn01 as s

class Verifica(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.base=Path(t.name)
        self.p=s.prepara(self.base)
        self.h=s.impronte(s.leggi(self.p))
        self.a=self.p/'Originali/Allegato-4.txt'
    def test_limitata(self):
        x=s.proposta(self.p,self.h)
        self.assertEqual([i for i,(a,b) in enumerate(zip(x.splitlines(),s.bozza.splitlines())) if a!=b],[1])
        self.assertEqual(x.split('CONCLUSIONI')[1],s.bozza.split('CONCLUSIONI')[1])
        self.assertIn('«'+self.a.read_text().split('. ',1)[1]+'»',x)
        self.assertEqual(s.impronte(s.leggi(self.p)),self.h)
    def test_mancante(self):
        self.a.unlink()
        self.assertNotIn('confronto',s.confronto(self.p,self.h))
        self.assertIsNone(s.proposta(self.p,self.h))
    def test_omonimo(self):
        self.a.unlink()
        self.a.symlink_to(self.base/'Pratiche/SYN-02/Originali/Allegato-4.txt')
        self.assertNotIn('Allegato-4',s.leggi(self.p))
    def test_negazione(self):
        self.a.write_text(self.a.read_text().replace('NON ',''))
        self.assertEqual(s.confronto(self.p,self.h)['verificare'],{'Allegato-4':'variato'})
        self.assertIsNone(s.proposta(self.p,self.h))
    def test_contrario(self):
        (self.p/'Originali/Allegato-3.txt').unlink()
        r=s.confronto(self.p,self.h)
        self.assertIn('confronto',r)
        self.assertIn('Allegato-3',r['verificare'])
    def test_ripresa(self):
        q=shutil.copytree(self.p,self.base/'copia')
        self.a.unlink()
        self.assertEqual(s.confronto(q,json.loads(json.dumps(self.h)))['verificare'],{})
        self.assertIsNotNone(s.proposta(q,self.h))
    def test_collega(self):
        (self.p/'Bozza.txt').write_text(s.bozza+'Riserva del collega')
        self.assertIsNone(s.proposta(self.p,self.h))
