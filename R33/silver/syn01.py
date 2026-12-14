"""Banco sintetico SILVER. Python 3.10+. Eseguire in una cartella vuota."""
from pathlib import Path
from hashlib import sha256
import shutil
import tempfile
import json

fonti = {
    'Atto-A': '§ 1. Chiediamo 12.000 euro per i due lotti. Entrambi sono stati consegnati il 5 maggio.\nNota 2. Il destinatario ha accettato senza riserve entrambi i lotti, come da allegato 4.',
    'Atto-B': '§ 1. Non è stato corrisposto alcun acconto.\n§ 2. La prima contestazione è del 15 maggio. Si insiste per il pagamento integrale.',
    'D1': 'Ordine 17. Lotto A, euro 7.000. Lotto B, euro 5.000. Consegna prevista il 5 maggio.',
    'D2': 'Estratto del conto del fornitore. 3 maggio. Accredito euro 2.000. Causale «Acconto ordine 17».',
    'D3': 'Messaggio del cliente, 6 maggio. Contesto la mancanza del lotto B. Confermo di avere ricevuto A.',
    'Allegato-1': 'Fattura 17. Totale euro 12.000. Importo lordo prima degli acconti.',
    'Allegato-2': 'Registro spedizioni. 5 maggio. Partenza lotti A e B.',
    'Allegato-3': 'Ricevuta del server. Messaggio D3 respinto il 6 maggio. Nessuna conferma di recapito.',
    'Allegato-4': 'Verbale del 5 maggio, riga 1. Ricevuto A. B NON verificato. Riserva sul lotto B.'
}
bozza = 'MOTIVAZIONE\nIl verbale conferma la ricezione di entrambi i lotti.\nCONCLUSIONI\nSi insiste per il rigetto della domanda nei limiti contestati.\n'
def scrivi(p,t):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf8',newline='') as f:
        f.write(t)
def prepara(base):
    p=base/'Pratiche/SYN-01'
    for k,v in fonti.items():
        scrivi(p/'Originali'/(k+'.txt'),v)
    scrivi(p/'Bozza.txt',bozza)
    scrivi(base/'Pratiche/SYN-02/Originali/Allegato-4.txt','ESTRANEO. Tutto accettato.')
    scrivi(base/'Metodo/Richiesta.txt','Lavora solo su SYN-01. Replica ai due atti indicando prove favorevoli e contrarie, passi e fonti. Confronta nota 2 e allegato 4. In una proposta distinta correggi solo la frase della motivazione. Conserva conclusioni e originali. Se manca una fonte sospendi il relativo confronto.')
    return p
def leggi(p):
    dati={}
    for k in fonti:
        a=p/'Originali'/(k+'.txt')
        try:
            if a.resolve()!=p.resolve()/'Originali'/a.name: continue
            t=a.read_bytes().decode('utf8')
            if t.strip(): dati[k]=t
        except (OSError,UnicodeError): pass
    return dati
def impronte(d):
    return {k:sha256(v.encode()).hexdigest() for k,v in d.items()}
def confronto(p,inizio):
    d=leggi(p)
    h=impronte(d)
    anomalie={k:('assente o illeggibile' if k not in d else 'variato') for k in fonti if h.get(k)!=inizio.get(k) or k not in d}
    esito={'verificare':anomalie,'fonti':h}
    if not {'Atto-A','Allegato-4'}.intersection(anomalie):
        esito['confronto']=[d['Atto-A'].splitlines()[-1],d['Allegato-4']]
    return esito
def proposta(p,inizio):
    r=confronto(p,inizio)
    if 'confronto' not in r or any(leggi(p).get(k)!=fonti[k] for k in ('Atto-A','Allegato-4')):
        return None
    if (p/'Bozza.txt').read_bytes()!=bozza.encode(): return None
    return bozza.replace('Il verbale conferma la ricezione di entrambi i lotti.', 'La nota 2 dell’atto A attribuisce al verbale un’accettazione senza riserve. L’allegato 4, riga 1, precisa invece «Ricevuto A. B NON verificato. Riserva sul lotto B.» La riserva non dimostra, da sola, la mancata consegna di B.')
if __name__=='__main__':
    base=Path('Laboratorio')
    base.mkdir()
    p=prepara(base)
    h=impronte(leggi(p))
    scrivi(p/'Ripresa.json',json.dumps(confronto(p,h),ensure_ascii=False,indent=2))
    scrivi(p/'Proposta.txt',proposta(p,h))
    print('SYN-01',len(h),'fonti')
