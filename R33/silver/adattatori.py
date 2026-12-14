"""Eseguire con python adattatori.py /percorso/privato/SKILL.md. Nessun invio."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import syn01

PIN = "daa293cf8edcfd233a47b662f547b057d57a0b0a67db207f1fd8b825f86fa954"
HEADER = {
    "Hydrogen": "Confronta prima ogni contestazione con gli originali, poi esegui la richiesta.",
    "Neon": "Valuta prima le letture contrapposte per ciascuna contestazione, poi esegui la richiesta."
}

def pacchetto(modello, skill, richiesta):
    if sha256(skill).hexdigest() != PIN:
        raise ValueError("Versione PCR diversa, verificare la fonte")
    return (HEADER[modello] + "\nSolo SYN-01 sintetico. Nessuna azione esterna o firma. "
            "Segnala risorse non accessibili.\n").encode() + skill + b"\nSYN-01\n" + richiesta

def verifica(modello, testo, skill, richiesta):
    if testo != pacchetto(modello, skill, richiesta):
        raise ValueError("Trasferimento non fedele")

def prova(skill):
    with TemporaryDirectory() as d:
        base = Path(d)
        syn01.prepara(base)
        richiesta = (base/'Metodo/Richiesta.txt').read_bytes()
        for modello in HEADER:
            testo = pacchetto(modello, skill, richiesta)
            verifica(modello, testo, skill, richiesta)
            if testo.count(skill) != 1:
                raise AssertionError("Corpo canonico")
            sezioni = skill.split(b"\n## ")[1:]
            if len(sezioni) != 12:
                raise AssertionError("Sezioni")
            for parte in sezioni + [b"Non riassumere", richiesta]:
                alterato = testo.replace(parte, b"", 1)
                try:
                    verifica(modello, alterato, skill, richiesta)
                except ValueError:
                    continue
                raise AssertionError("Perdita accettata")
            print(modello, sha256(testo).hexdigest(), "14 omissioni respinte")

if __name__ == "__main__":
    prova(Path(sys.argv[1]).read_bytes())
