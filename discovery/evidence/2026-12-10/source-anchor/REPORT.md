# R33 · Prova di ancoraggio delle fonti

**Esito:** 8 gruppi di test su Linux in namespace di rete isolato, Python standard library e solo dati sintetici. Nessun servizio, modello, dato di studio o nuovo codice di terzi.

Il prototipo R33 risolve un identificativo opaco nel catalogo locale delle citazioni ammesse per il progetto. Accetta solo il documento e la revisione registrati. Confronta SHA-256 dello snapshot, controlla il tipo e i limiti e restituisce soltanto il passaggio UTF-8 approvato. Due formati di risposta simulati puntano allo stesso ID. Non interpreta come percorso alcuna indicazione proveniente dall'adattatore.

Il controllo rifiuta riferimenti sconosciuti, errori di progetto o documento, revisioni obsolete anche a parità di byte, contenuti cambiati anche a parità di revisione dichiarata, UTF-8 non valido, intervalli fuori limite o spezzati nel mezzo di un carattere, snapshot oltre 64 KiB, estratti oltre 4 KiB e coordinate PDF in questo percorso. La prova dà accesso al solo estratto in uscita, ma legge l'intero snapshot in memoria **localmente** per validarne il digest. Il catalogo è un dato locale già ammesso per la prova: non è un sistema di autenticazione/autorizzazione, e il digest non rende autentica la fonte né dimostra che sostenga un'affermazione. Nessuna prova sulla paginazione PDF, OCR, Drive o API dei modelli.

## Confronto selettivo

Il [README Microsoft DocAtlas-Harness al commit 183be54](https://github.com/microsoft/DocAtlas-Harness/blob/183be5498432b0e911e6e74daa177f8b6fd2532f/README.md) descrive ricerca, lettura selettiva e note con citazioni alla pagina originale. La [licenza del repository a quel commit](https://github.com/microsoft/DocAtlas-Harness/blob/183be5498432b0e911e6e74daa177f8b6fd2532f/LICENSE) è MIT. Qui verifichiamo una regola R33 diversa e più circoscritta: identità e revisione della sorgente testuale e passaggio esatto. Confronto documentale, non esecuzione o benchmark di DocAtlas; nessun sorgente upstream incorporato.

## Riproduzione

Dalla directory contenente i due file Python:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_source_anchor
```

Primo passo successivo già collaudato: due ipotesi alternative partono dalla stessa bozza e ognuna vede solo i propri antecedenti, senza mutare l'archivio. Approvazione e promozione non sono implementate. Frame e prove live di T17 restano fuori perimetro.
