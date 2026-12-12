# R33/T16 — Nessun esito implicito da due valori incompatibili

Riprodotto e corretto un difetto al rientro delle risposte del banco: prima, se la risposta diceva sia «questione chiusa» sia «questione aperta» ripetendo lo stesso campo, il lettore nativo conservava solo l’ultimo valore. Il verificatore ora rifiuta l’intera risposta, anche se quell’ultimo valore sarebbe corretto. La stessa regola vale per un campo ripetuto in una singola citazione e per due scritture equivalenti della stessa chiave. Campi omonimi in due citazioni diverse e testo contenente virgolette o un esempio di JSON rimangono legittimi.

L’ingresso del verificatore scarta una grammatica non valida e controlla i nomi decodificati nel loro oggetto; il limite è 8192 byte UTF-8 e 32 livelli strutturali. La CLI rifiuta anche un file che non si decodifica in UTF-8. Non cambia la grammatica dei tre casi originali né di C1. Il controllo si applica al **contenuto finale consegnato al verificatore**, non a tutti i messaggi dei protocolli esterni, e non giudica contraddizioni formulate in prosa con chiavi diverse.

50 gruppi superati in Node 24.24.0, da sorgenti Git pulite, senza rete: nove nuovi, 41 regressioni, comprese entrambe le rappresentazioni simulate. Controllo manuale della CLI: risultato corretto accettato, doppio esito rifiutato con uscita 1, UTF-8 malformato con uscita 2. Nessun provider, modello, account, documento reale o spesa. Non sono state aggiunte dipendenze.

Riproduzione dalla directory discovery/v2/qualification/docx-source, sostituendo NODE con il percorso assoluto:
    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 NODE --test --test-reporter=tap \
      lab_json.test.mjs portable_counter.test.mjs studio_fixture.test.mjs \
      negative_register.test.mjs evidence_handoff_lab.test.mjs source_validator_lab.test.mjs \
      ../codex-wire/wire.test.mjs
