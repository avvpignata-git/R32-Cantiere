# T16 – Scheda di ricerca con fonti contrarie

11 dicembre 2026. Prototipo in sola lettura su una pratica fittizia.

La scheda raccoglie quesito, riscontri favorevoli e contrari e verifiche aperte. Gli
estratti riportano documento, revisione e intervallo di byte. L'incarico e il
quesito arrivano dallo stato locale fidato; un risultato di un'altra pratica,
bozza, selezione, revisione, incarico o quesito non può essere riutilizzato.

Il laboratorio distingue «nessuna fonte contraria fornita» da «fonte non
verificabile». Nel secondo caso non restituisce la scheda né l'identità della
fonte rifiutata. Una fonte fuori bozza, senza ancora ammessa o modificata
non passa. Se la scheda integrale non entra nel limite di byte JSON UTF-8,
non ne restituisce una ridotta. Il conteggio non rappresenta token del modello
o dimensione dell'anteprima leggibile. Tutte le fonti della scheda sono
obbligatorie ai soli fini della resa: non sono decisioni approvate. Le
classificazioni favorevole/contrario sono input sintetici, non inferenze né
valutazioni del diritto o della completezza della ricerca.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`, su Linux:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v \
  test_research_brief test_correction_rehearsal test_specialist_review test_branch_sources
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B research_brief_example.py
```

6 gruppi nuovi + 18 regressioni offline. Nessun provider, ricerca giuridica
reale, Frame, conto o servizio di indicizzazione esterno coinvolti. Nessuna
dipendenza di produzione acquisita. L'anteprima è in EXAMPLE.txt.

## Prova successiva avviata

`test_research_coverage`: su tre righe fittizie con attesi assegnati a mano,
SQLite FTS5 trova una sola fonte pertinente cercando «comunicazione» e due
aggiungendo l'alternativa «notifica», senza includere la riga fuori tema.
È un solo caso a lessico controllato, non una misura generale di richiamo e
non un suggerimento di adottare SQLite. La prossima verifica confronterà
criteri indipendenti su un campione più vario e renderà visibili i limiti
prima che i risultati entrino nella scheda.
