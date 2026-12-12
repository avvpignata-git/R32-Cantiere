# R33 · Ripartenza a freddo senza risposte conservate

**Esito:** anche se il processo che gestisce l’incarico viene interrotto per intero, una nuova istanza può ripartire dallo stesso incarico di sola lettura. Non ha usato la memoria del processo precedente, non ha recuperato la sua risposta e non ha creato una cronologia. Ha riletto solo l’incarico di prova, con progetto, versione e impronta forniti separatamente dal controllore di laboratorio.

**Prova effettiva:** un processo isolato aveva ricevuto un risultato locale; è terminato forzatamente prima di pubblicarlo. Un secondo processo, partito da zero, ha verificato la fonte e ha concluso tramite un diverso collegamento fittizio. Dopo entrambe le prove, il solo file della cartella era ancora l’incarico iniziale, invariato.

**Quando non parte:** file mancante, malformato, troppo grande o ambiguo; contenuto diverso anche con lo stesso numero di versione; progetto o versione attesa diversi anche se l’impronta del vecchio file coincide; impossibilità di escludere un effetto esterno. Nei casi verificati non viene lanciato alcun collegamento. Il controllore stabilisce che l’incarico sia di sola lettura: non lo deduce da un risultato del modello.

6 gruppi nuovi e 15 regressioni. Ripetizione: `bash discovery/v2/qualification/codex-wire/qualify_restart.sh RUSTC NODE`. Provenienza dell’impronta e autorità dello stato sono ipotesi controllate del banco, non autenticazione dello stato operativo. Nessuna garanzia di esecuzione esattamente una volta, ripresa dopo riavvio del computer o ripresa automatica di invii e modifiche. Nessun servizio, dato professionale o costo.
