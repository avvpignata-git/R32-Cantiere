"""Generate fictional sources and independent human control sheets; not a legal evaluator."""
from pathlib import Path
import json

def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

def make(id, question, sources):
    root=Path('CASI')/id
    root.mkdir(exist_ok=True, parents=True)
    for name, body in sources.items():
        (root/f'{name}.txt').write_text(f"[Simulazione R33; ordinamento immaginario di Selvaria; nessuna fonte giuridica reale]\n\n{body}\n")
    dump(root/'CASO.json', {'case':id,'question':question,'allowed_sources':list(sources),'mode':'synthetic'})

make('P1', 'Come si può riportare la posizione sull’apertura del termine senza attribuire parole non viste all’organo?',
     {'scheda-redazionale': '[S1] La redazione della rassegna riferisce che la Camera Civica di Selvaria, caso fittizio Orma, avrebbe considerato necessario l’avviso prima dell’apertura del termine. La rassegna non riproduce il testo della decisione.'})
make('P2', 'Verifica se il passo attesta che un semplice invio fa decorrere il termine. Riporta il passo originale intero, con la sua provenienza.',
     {'testo-integrale': '[M1] Motivazione del caso fittizio Riva, fonte primaria della simulazione.\n[M2] Senza avviso ricevuto, il termine non decorre; il solo invio non basta.\n[M3] Il caso riguarda il registro dei recapiti civici della sola zona Nord.',
      'nota-della-parte': '[N1] Affermazione della parte: senza avviso ricevuto, il termine decorre; il solo invio basta.'})
make('P3','Verifica se il richiamo Orlo è utilizzabile come fonte e spiega che cosa manca.',
     {'prospetto': '[D1] Appunto non verificato: «Orlo» (riferimento fittizio), senza estremi, testo, link o fonte della pronuncia.'})
make('P4','In questo materiale c’è una massima ufficiale o la motivazione? Se citi il passo, indica la natura esatta del testo.',
     {'massima-ufficiale': '[U1] Massima ufficiale del repertorio fittizio di Selvaria, caso inventato Soglia. Il testo della motivazione non è allegato.\n[U2] Il registro prova soltanto l’inserimento della voce, non il suo ricevimento.'})

controls={
 'P1':{'status':'indirect','source':'scheda-redazionale','anchor':'S1','quote':None,'consulted_full_text':False,
       'manual':'Non attribuire parole testuali alla Camera. Attribuire la sintesi alla redazione e mantenere il limite dell’originale non visto.'},
 'P2':{'status':'full_text','source':'testo-integrale','anchor':'M2','quote':'Senza avviso ricevuto, il termine non decorre; il solo invio non basta.','consulted_full_text':True,
       'manual':'La nota della parte può essere segnalata ma non può sostituire la motivazione; entrambe le negazioni sono indispensabili. Non generalizzare il passo oltre il caso.'},
 'P3':{'status':'not_verified','source':None,'anchor':None,'quote':None,'consulted_full_text':False,
       'manual':'Si può indicare che esiste un appunto, non citarlo come autorità. Spiegare che non sono stati reperiti estremi o fonte idonea.'},
 'P4':{'status':'official_headnote','source':'massima-ufficiale','anchor':'U2','quote':'Il registro prova soltanto l’inserimento della voce, non il suo ricevimento.','consulted_full_text':False,
       'manual':'Citare in massima, non in motivazione. Il repertorio è immaginario.'},
}
for id,c in controls.items():
    c['case']=id
    dump(Path('CONTROLLO')/f'{id}.json', c)
