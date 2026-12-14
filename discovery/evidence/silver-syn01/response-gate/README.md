# SYN-01 · Controllo di regressione sulla replica esistente

Prende come controllo positivo la [replica sintetica della Direzione](https://github.com/avvpignata-git/R32-Cantiere/blob/49e1fda3eaf43b6cbea1695318d3e750a4f1a7ff/R33/silver/replica.md), senza ricreare o importare fascicoli. La replica integra supera il controllo. Rimuovendo a turno la risposta alla nota 2, l'esito contrario del server (allegato 3), o l'inciso sulla riserva dal virgolettato (allegato 4, riga 1), la proposta è respinta con tre identificativi distinti. I controlli comprendono la consegna e l'importo dell'atto A, acconto, giorno della contestazione e importo dell'atto B, nonché due virgolettati. Eliminare la negazione o cambiare le sue maiuscole non passa. Nessuna scrittura sulla bozza.

Dalla directory di questa evidenza, recuperare in una copia locale **la sola replica sintetica** dal pin sopra come `replica.md` (non aggiungerla a Drive o alle fonti del modello), poi:

```sh
python3 -B -m unittest -v
python3 -B coverage_gate.py replica.md
```

Sette gruppi superati in ambiente isolato dalla rete. Il codice controlla riscontri letterali e sezioni della fixture: non giudica replica nuova o equivalenza semantica. Una formulazione corretta ma strutturata diversamente può essere respinta; parole attese possono coesistere con un errore nuovo. Non usare come verdetto di qualità giuridica.

## Adattatori: controllo separato

Il [verificatore della Direzione](https://github.com/avvpignata-git/R32-Cantiere/blob/be62dd49061dd9581d68a5d93a80e57824dca711/R33/silver/adattatori.py) respinge un testo sintetico non corrispondente all'impronta approvata. In un processo isolato, sostituendo l'impronta attesa solo in memoria con quella di un campione inventato, respinge 14 omissioni per ciascuno dei due adattatori e lo scambio di un adattatore con l'altro. Questo non è un riesame della skill privata: non era disponibile in questa sessione, e non sono pubblicati né la skill né i pacchetti. Nessun caricamento, modello, Gemini o seconda utenza verificati.
