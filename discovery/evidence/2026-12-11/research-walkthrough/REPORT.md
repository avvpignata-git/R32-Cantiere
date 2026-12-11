# T16 – Un solo percorso dalla ricerca alla scheda

11 dicembre 2026. Stessa pratica sintetica e stesso quesito, due ricerche
veramente eseguite su SQLite FTS5 in memoria. La ricerca letterale produce la
scheda con un riscontro a favore e nessun contrario tra i risultati esaminati.
Quella estesa riporta due riscontri a favore, uno contrario e due scarti
motivati. Limitando la seconda lista ai primi quattro, il contrario sparisce
dalla scheda e il taglio resta visibile. Anche senza tagli, la fonte formulata
come «non aver ricevuto la lettera» è fuori dal risultato. In tutte le varianti
il prossimo lavoro è cercare attestazioni di ricezione o mancata ricezione con
formulazioni diverse; non certificare che non esistano.

Le classificazioni sono fornite dalla fixture di laboratorio, non inferite
da SQLite o da un modello. La scheda non modifica nulla, non salva uno
storico e non gestisce autorizzazioni. Non è un servizio per la ricerca legale.

## Donatore ICM: cosa vale la pena testare
 
La qualificazione architetturale resta nella specifica T17 (5a9be21); T16
conserva qui solo le evidenze del percorso sperimentale e i riferimenti utili.

- [Video indicato](https://youtu.be/KLRIjQHptxo): verificata la pagina pubblica e
  il titolo; in questa sessione non acquisita la trascrizione. Nessuna
  affermazione del video trattata come risultato sperimentale.
- [Paper v2](https://arxiv.org/html/2603.16021v2), §§3–5: sequenze leggibili con
  file di passaggio, regole stabili separate dai materiali del lavoro e
  caricamento mirato. Le osservazioni sugli utilizzatori non sono una prova
  controllata, e gli autori delimitano il metodo rispetto alla collaborazione
  in tempo reale. La pagina del paper reca CC BY 4.0, distinto da MIT per
  il repository.
- [Skill e sorgenti](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c):
  pin verificato; LICENSE MIT, copyright Jake Van Clief. Tre idee da provare:
  indice radice breve, contratto locale che indica gli input, separazione fra
  regole stabili e materiali della singola lavorazione. I cinque livelli
  fisici di ICM sono modi di trovare i file, non sostituiscono i sette livelli
  di provenienza R33. Non installata la skill, non copiati template o script.
- Gli script opzionali, letti staticamente, possono servire da riferimento:
  index.py genera indici da metadati Markdown, links.py controlla esistenza
  dei riferimenti, viz.py rende grafi, quotes.py normalizza il testo per la
  ricerca nella fonte. Il controllo links.py su esistenza non dimostra che un
  file sia pertinente alla pratica o che vada letto dal modello. quotes.py
  normalizza con un alfabeto ASCII e la lista di negazioni esaminata è inglese:
  non sostituisce il controllo letterale italiano di R33.
- Primo test del prossimo lotto: un indice di ingresso rinvia a una sola
  raccolta e quella al documento; una strumentazione della lettura mostra
  che la raccolta estranea non viene aperta. È un percorso deterministico
  su mappa fittizia, non prova dell'autonomia di un modello. La prossima
  misura confronta copertura delle fonti e byte effettivamente aperti con
  caricamento integrale, senza confondere indici con istruzioni.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B research_walkthrough.py
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v \
   test_research_walkthrough test_research_screening test_research_coverage test_research_brief \
   test_correction_rehearsal test_specialist_review test_branch_sources test_context_walk
```

Quattro test di percorso, 36 regressioni, un primo test di navigazione (41
totali). Esecuzione manuale isolata, nessun modello o documento reale.
