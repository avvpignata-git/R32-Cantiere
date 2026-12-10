# R33 · Scheda di revisione in sola lettura

**Esito:** sei nuovi gruppi offline e sei regressioni passati, Python standard library e solo dati sintetici. La scheda non muta lo stato e non approva nulla. Vedi [esempio riproducibile](EXAMPLE.txt).

Il revisore vede su righe distinte: progetto, bozza e sua revisione, procedura vigente, riferimenti delle decisioni già approvate, nuova proposta espressamente non approvata, fonti effettivamente verificabili con documento/revisione ed estratto. Una fonte dell'altra bozza o non più disponibile produce un conteggio, non un ID né testo. Se cambia la bozza, la revisione, la procedura o l'insieme ordinato di decisioni, la vecchia proposta non viene renderizzata come corrente. Limite di 16 riferimenti distinti; controlli e separatori di riga nella proposta non possono spostare il testo in un nuovo campo. Output testo semplice, non HTML, nessuna garanzia anti-inganno visivo oltre i controlli citati.

L'esempio fictizio riguarda un elenco di allegati mancante. L'estratto prova soltanto che la frase mostrata si trova nello snapshot sintetico registrato, non che la fonte sia autentica o che la proposta sia fondata. Il prototipo non interagisce con API, modelli, account, archivio, Frame o T17.

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B review_packet_example.py
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_review_packet test_branch_sources
```

**Lotto successivo avviato:** anteprima delle modifiche a una procedura. Prima prova: mostra la riga proposta senza cambiare la procedura vigente e rifiuta una revisione di partenza vecchia. Confronto con comportamenti documentati dei donatori da qualificare separatamente.
