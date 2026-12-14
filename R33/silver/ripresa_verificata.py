"""SYN-01. python -m unittest -v ripresa_verificata. Nessun accesso di rete."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import syn01 as banco

QUI = Path(__file__).resolve().parent

def riapri(p):
    # La revisione di riferimento di questa sola fixture è esterna alla copia.
    stop = {'riprendere': False, 'rettifica': None}
    try:
        if p.is_symlink() or any((p/n).is_symlink() for n in
                ('Ripresa.json','Bozza.txt','Proposta.txt','Originali')):
            return stop
        stato = json.loads((p/'Ripresa.json').read_bytes())
        attese = banco.impronte(banco.fonti)
        if stato['fonti'] != attese:
            return stop
        r = banco.confronto(p, attese)
        # Non esporre al collega estratti o proposte salvati prima della verifica.
        if r['verificare']:
            return dict(stop, riesaminare=sorted(r['verificare']))
        nuova = banco.proposta(p, attese)
        if not nuova or nuova.encode() != (p/'Proposta.txt').read_bytes():
            return stop
        return {'riprendere': True, 'rettifica': nuova}
    except (ValueError, KeyError, TypeError, OSError, RuntimeError):
        return stop

class Subentro(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        subprocess.run([sys.executable, QUI/'syn01.py'], cwd=base, check=True,
                       stdout=subprocess.DEVNULL)
        self.p = shutil.copytree(base/'Laboratorio/Pratiche/SYN-01',base/'copia')
        shutil.rmtree(base/'Laboratorio')
        self.a = self.p/'Originali/Allegato-4.txt'

    def leggi(self):
        return json.loads(subprocess.check_output([sys.executable, __file__, self.p]))

    def test_copia_e_virgolettati(self):
        r = self.leggi()
        self.assertTrue(r['riprendere'])
        self.assertEqual(r['rettifica'].splitlines()[2:], banco.bozza.splitlines()[2:])
        replica = (QUI/'replica.md').read_text(encoding='utf8')
        for passo in ('Ricevuto A. B NON verificato. Riserva sul lotto B.', 'Acconto ordine 17'):
            self.assertIn('«'+passo+'»', replica)
            self.assertIn(passo, self.a.read_text() if passo.startswith('Ricevuto') else
                          (self.a.parent/'D2.txt').read_text())

    def test_mutazioni_singole(self):
        for f in self.a.parent.glob('*.txt'):
            with self.subTest(f=f.name):
                prima = f.read_bytes()
                f.write_bytes(prima.replace(b'NON ', b'') if f==self.a else prima+b'!')
                self.assertEqual(self.leggi(),dict(riprendere=False,rettifica=None,
                                                  riesaminare=[f.stem]))
                f.write_bytes(prima)

    def test_allegato_illeggibile_e_assente(self):
        self.a.write_bytes(b'\xff')
        self.assertIsNone(self.leggi()['rettifica'])
        self.a.unlink()
        self.assertIsNone(self.leggi()['rettifica'])

    def test_concorrenza(self):
        for nome in ('Proposta.txt','Bozza.txt','Ripresa.json'):
            f = self.p/nome
            prima = f.read_bytes()
            f.write_bytes(prima+b'X')
            self.assertFalse(self.leggi()['riprendere'])
            self.assertEqual(f.read_bytes(),prima+b'X')
            f.write_bytes(prima)

if __name__ == '__main__':
    print(json.dumps(riapri(Path(sys.argv[1]))))
