# R33/T16 — Stesso controllo dopo il cambio di collegamento

Il quarto caso fittizio C1 mette a confronto una ricevuta con un registro che non la conferma. Le due connessioni simulate (formati Codex App Server e ACP) hanno ricevuto byte uguali, nessuna risposta attesa. Una restituisce il testo finale, l’altra lo invia in più frammenti. Il verificatore accetta la risposta completa su entrambe e rifiuta con lo stesso esito un risultato che nasconde il conflitto, perde il registro, lo sostituisce con un’altra pratica o dichiara una certezza indebita. Risposte interrotte, di un incarico superato o provenienti dall’altro collegamento vengono fermate prima del verificatore.

Sette casi nuovi, 34 regressioni, 41 test superati offline. I tre fascicoli di prova e controlli v1 sono invariati anche byte per byte. L’estensione v2 introduce solo C1: l’input e le istruzioni sono separati dal controllo atteso. La CLI riconosce entrambi i formati di risposta.

## Riproduzione

Dalla directory `discovery/v2/qualification/docx-source`, con percorso assoluto di Node al posto di `NODE`:
```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 NODE --test --test-reporter=tap \
  portable_counter.test.mjs studio_fixture.test.mjs negative_register.test.mjs \
  evidence_handoff_lab.test.mjs source_validator_lab.test.mjs ../codex-wire/wire.test.mjs
NODE studio_fixture_cli.mjs build-v2 /percorso/nuovo
NODE studio_fixture_cli.mjs score C1 /percorso/nuovo/CONTROL/C1.json
```

Gli adattatori sono simulati in memoria con i lettori già presenti. Le sette sezioni della capsule in questa prova sono costruite nel banco, non dal proiettore Rust; nessun processo Codex, Workspace, modello, fascicolo reale o costo. Non prova qualità o selettività di un modello. Il formato è di laboratorio, non una scelta definitiva.
