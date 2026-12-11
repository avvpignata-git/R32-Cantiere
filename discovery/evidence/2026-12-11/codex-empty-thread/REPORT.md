# T16 — Apertura di una sessione vuota Codex

Sul PC Windows è stato individuato il binario ufficiale già in uso dall'app, versione 0.177.0-alpha.2.1. Versione e help confermano App Server via stdio e generazione degli schemi. Il binario non è sul PATH. Il controllo era in sola lettura: non ha aperto una sessione, generato schemi, riusato il profilo dell'utente o inviato un prompt. La versione Windows è diversa da 0.172.0-alpha.2, usata per la verifica formale precedente.

Il nuovo probe mette profilo e progetto in cartelle temporanee vuote, usa il trasporto locale su stdin/stdout e si ferma dopo la risposta a thread/start. Richiede che il thread sia effimero, nella cartella attesa, in sola lettura e senza turni. Non inoltra prompt o richieste del server e non salva gli identificatori. Il chiamante deve imporre l'isolamento di rete a livello di sistema. Non è un adapter per la prova live né gestisce l'autenticazione.

Tre verifiche offline con processo fittizio: una sessione vuota e in sola lettura è accettata; un controllo remoto attivo e una sessione con un turno preesistente sono rifiutati. Il binario vero in Linux isolato ha confermato il blocco all'apertura della sessione: il sandbox interno non si inizializza. Nessun prompt inviato, nessun accesso all'account, nessun costo. La prova reale del ciclo non è ancora riuscita.

Riproduzione su Linux: nella cartella discovery/v2/qualification/codex-wire eseguire (con un Python assoluto):

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /percorso/python -m unittest -v test_empty_thread_probe
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /percorso/python probe_empty_thread.py /percorso/codex
```

Per Windows prima ottenere un ambiente temporaneo autorizzato, isolato dalla rete, con il binario ufficiale; confrontare anche i suoi schemi effettivi. Non indebolire le protezioni per far passare il test Linux. Il banco G0 T17 resta separato: initialize/account/read non dimostrano l'apertura della sessione T16.
