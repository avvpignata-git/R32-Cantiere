"""Verifica una copia di soli ingressi. Esportare Bozza in testo semplice."""
from pathlib import Path
from tempfile import TemporaryDirectory
from syn01 import prepara
import sys

def verifica(root):
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        p=prepara(base)
        attesi={f.relative_to(base):f.read_bytes() for f in [*p.glob('Originali/*.txt'),p/'Bozza.txt',base/'Metodo/Richiesta.txt']}
    if root.is_symlink() or not root.is_dir():
        raise ValueError('radice')
    ammessi=set(attesi) | {a for f in attesi for a in f.parents}
    for f in root.rglob('*'):
        if f.is_symlink() or f.relative_to(root) not in ammessi:
            raise ValueError(f)
    for nome, riferimento in attesi.items():
        f=root/nome
        if not f.is_file():
            raise ValueError(nome)
        dati=f.read_bytes()
        if nome.name=='Bozza.txt':
            dati=dati.removeprefix(b'\xef\xbb\xbf').replace(b'\r\n',b'\n')
            if dati==riferimento.removesuffix(b'\n'):
                continue
        if dati!=riferimento:
            raise ValueError(nome)
    return len(attesi)

if __name__=='__main__':
    print(verifica(Path(sys.argv[1])), 'ingressi verificati')
