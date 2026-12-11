# T16 — Incarico Rust con Codex ufficiale e risposta simulata

Banco di prova: il nucleo Rust produce la richiesta fittizia, il raccordo Node la abbina alla sessione e l'App Server di Codex la inoltra a un simulatore su 127.0.0.1. Solo la risposta è finta; in un collaudo riuscito il programma Codex e il suo protocollo sono reali. Il simulatore accetta al massimo una richiesta al percorso atteso, non ammette l'intestazione di autorizzazione, controlla il contenuto effettivo e risponde con testo fisso. Non rappresenta un account Codex Plus o un modello.

Il processo di test può partire solo in un namespace con loopback e senza rotta IPv4, con profilo e progetto effimeri, protezioni in sola lettura e strumenti shell disabilitati. Nulla viene inviato ai fornitori; nessun costo o dato professionale.

In locale sono passati la proiezione Rust, la costruzione del frame a partire da quella proiezione e i due casi negativi di progetto/revisione, oltre a sei regressioni della sessione vuota. Il primo [run 48848882972](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48848882972) ha ripetuto con successo la sessione vuota ma si è fermato prima dell'invio per il launcher del compilatore; il tentativo seguente richiama direttamente il compilatore già installato sul runner.

Il [secondo run 48849016081](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48849016081) è passato: Codex ufficiale ha ricevuto il pacchetto Rust su una vera sessione, il simulatore locale ha ricevuto una sola richiesta con il pacchetto esatto e R33 ha riacquisito il testo corrispondente al turno. Nessun copia-incolla e nessuna chiamata a Codex Plus. I test negativi del formato (progetto/revisione) sono separati dall'unico turno vero del collaudo; non è ancora stata provata una revisione che cambia mentre questo turno è in corso.

Passo seguente: sono presenti tre notifiche non classificate nel log. Il risultato è di laboratorio, non di un adapter pronto. È iniziato il confronto con l'inventario delle notifiche del protocollo ufficiale; applicare poi il controllo sulla revisione corrente anche durante il turno reale di laboratorio.
