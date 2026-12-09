# R32 – Mandato di convergenza e piano sperimentale 01

Data: 6 dicembre 2026. Provenienza: DIREZIONE ARCHITETTONICA. Destinatari: DELIRI CREATIVI, CANTIERE R32, Studio.
Baseline verificata su Drive: [Dossier unitario v0.7](https://drive.google.com/file/d/1PBBg-mrBjt__YYm7gxH2_JN4ebRIZYtg/view), ID 1PBBg-mrBjt__YYm7gxH2_JN4ebRIZYtg. Nessuna versione successiva individuata al momento della consultazione.
Stato: indirizzo metodologico e preferenza linguistica approvati dallo Studio in chat; piano di prove proposto dalla DIREZIONE, da attuare nei limiti del mandato operativo vigente. Non è la v1.0 del dossier, non sostituisce le fonti, non autorizza nuovi acquisti o dati professionali. Nessun nuovo LAB numerato.

## 1. Decisione sopravvenuta

Lo Studio ha approvato la scelta preferenziale, soggetta a collaudo, di Rust/Axum/Tokio per il Core deterministico, Python per cognizione, documenti e integrazioni, TypeScript per le interfacce web, SQLite per la persistenza canonica locale. Il criterio della scelta è tecnico, non la mera continuità con il preventivo Matteini; la necessaria istruttoria contrattuale MU02 rimane distinta. Le ulteriori preferenze illustrate nella proposta di convergenza del 6 dicembre non sono per ciò solo deliberate. La v0.7 e tutte le fonti rimangono immutate. Non costruire due Core completi: una fetta verticale Rust, comparatore circoscritto Python soltanto se emergono difficoltà concrete o un vantaggio da misurare. Nessuna scelta di modello, harness, gateway, renderer o servizio ulteriore è qui promossa a produzione.

## 2. Mandato permanente per DELIRI CREATIVI

R32 entra nella fase di convergenza, selezione tecnologica e sperimentazione concreta.

La fase di acquisizione indiscriminata delle tecnologie è terminata. Rimane ferma la tua funzione di ricerca, esplorazione e individuazione delle opportunità, ma cambia il criterio con cui devono essere valutate e trasmesse alla DIREZIONE ARCHITETTONICA.

### 2.1 Valutazione delle nuove tecnologie

Prima di proporre qualsiasi nuova tecnologia, consulta il dossier vigente e le successive decisioni architetturali depositate nella cartella comune R32.

Per ogni tecnologia potenzialmente interessante devi rispondere espressamente alle seguenti domande:

- A che cosa serve concretamente in R32?
- Quale esigenza professionale o tecnica soddisfa?
- Quale componente, tecnologia o sviluppo proprietario già previsto dovrebbe sostituire, integralmente o parzialmente?
- Se non sostituisce nulla, quale lacuna effettiva dell'architettura colma?
- Quali vantaggi presenta rispetto alla soluzione preferenziale già individuata?
- Quali ulteriori dipendenze, costi, complessità e rischi introduce?
- Quale sperimentazione concreta consentirebbe di dimostrarne la superiorità?
- È utile introdurla adesso oppure è preferibile conservarla per una futura evoluzione?

Non è sufficiente che una tecnologia sia innovativa, promettente o particolarmente interessante.

### 2.2 Criterio di selezione

Privilegia sistematicamente le soluzioni che consentono di eliminare componenti, ridurre lo sviluppo proprietario, semplificare l'architettura, migliorare la qualità del lavoro professionale o diminuire i costi.

Non proporre l'affiancamento di più tecnologie che assolvono alla medesima funzione, salvo dimostrata complementarità.

Quando una nuova tecnologia appare superiore a quella già prevista, proponi espressamente la sostituzione della precedente.

Le tecnologie prive di una collocazione funzionale precisa rimangono nel patrimonio della ricerca e non entrano automaticamente nel dossier operativo.

### 2.3 Classificazione delle proposte

Classifica ogni nuova acquisizione come:

- SOSTITUTIVA: candidata a prendere il posto di un componente esistente;
- INTEGRATIVA: destinata a colmare una lacuna concreta;
- SEMPLIFICATIVA: destinata a eliminare dipendenze, codice o sottosistemi;
- EVOLUTIVA: interessante per una fase successiva;
- RIDONDANTE: già adeguatamente rappresentata nell'architettura;
- NON PERTINENTE: priva di utilità concreta per R32.

### 2.4 Convergenza tecnologica

Collabora attivamente con la DIREZIONE ARCHITETTONICA nell'individuazione delle sovrapposizioni già presenti nel dossier.

Non limitarti a segnalare nuove tecnologie: proponi anche l'accantonamento, la sostituzione, l'accorpamento e la semplificazione di quelle precedentemente individuate.

Assumi quale nuovo indirizzo preferenziale dello Studio:

- Rust, Axum e Tokio per il Core deterministico;
- Python per l'infrastruttura cognitiva, documentale e le integrazioni;
- TypeScript per le interfacce web;
- SQLite per la persistenza canonica locale.

Le preferenze restano soggette a collaudo.

### 2.5 Trasmissione delle acquisizioni

Mantieni il protocollo permanente di scambio documentale attraverso la cartella R32 di Google Drive.

Trasmetti esclusivamente contributi incrementali, motivati e corredati da una proposta precisa di collocazione, sostituzione o accantonamento.

Non assumere autonomamente decisioni architetturali, non autorizzare installazioni o spese e non ampliare il programma sperimentale senza una concreta giustificazione.

Il nuovo obiettivo non è accumulare tecnologie, ma contribuire alla costruzione della migliore architettura possibile con il minor numero di componenti necessari.

## 3. Piano concreto: due percorsi paralleli

### Percorso A – autonomia del CANTIERE, precedenza operativa

A0. Dopo installazione, verificare boot effettivo dal disco, versione, spazio, RAM, CPU, rete, aggiornamenti, riavvio, account, accesso remoto ristretto e disponibilità del patrimonio recuperato. C0 già circoscritto al recupero del codice per decisione dello Studio, nessuna attestazione di backup integrale. L'installazione di Linux è in corso secondo l'ultima comunicazione dello Studio; non attestare completamento prima del riscontro. Mini laboratorio, non macchina di produzione e non proxy per dati professionali.

A1. LAB di dossier 01/02, gate C1: Antigravity come primo esecutore da qualificare, non già disponibile; verificare piattaforma, piano, interfaccia ufficiale non interattiva, condizioni, quote e diniego di tool. Installazioni minime nel mandato, solo da fonti verificate, nessun acquisto. Git locale, toolchain necessarie a una fixture; niente stack di modelli o container preventivo. OpenCode come fallback proposto se Antigravity non funziona o non è disponibile nelle condizioni autorizzate. Nessuna estrazione credenziali né proxy non consentito.

A2. LAB-03/04, gate C2–C4: rifondare Director, non riattivare il precedente Dot come se fosse operativo. Un solo canale di incarichi; GitHub privato come preferenza da qualificare, Drive bridge già recuperato come alternativa, non seconda coda. Dal telefono, job con ID/versione, ricezione effettiva, modifica su repo sintetico, test automatici, commit, esito restituito, valutazione Director, difetto deliberato rilevato da revisore indipendente, correzione, verifica. C2/C3 richiedono canale reale senza relay umano. Judge deterministico distinto dal report dell'esecutore. Codex candidato revisore; alternativa già autorizzata solo se qualificata.

A3. LAB-05, gate C5: 24 ore consecutive, almeno tre incarichi concatenati, reboot reale durante lavoro, interruzione rete, prova quota reale o simulata marcata, duplicato/esito tardivo, riconciliazione e correzione; evidenze, zero interventi umani ordinari. Se fallisce, bloccare la dichiarazione di autonomia, adottare provvisoriamente esecuzione presidiata senza falsificare il gate. Non bloccare esperimenti sintetici indipendenti.

### Percorso B – prodotto R32, prima pratica sintetica

B1. LAB-06/10/17, con LAB-18/20 per i rispettivi sottotest: inventariare sorgenti BASIC riusabili; non riscriverli alla cieca. Realizzare una fetta verticale minima Rust/Axum/Tokio/SQLite: una pratica fittizia, un documento PEC sintetico con allegato, registrazione originale immutabile e hash, duplicato, estrazione proposta, locator, Frame JSON derivato, comando di approvazione/rifiuto con versione e permessi, query di stato, recupero dopo arresto. Eventi approvati unici, nessuna mutazione non autorizzata, nessuna perdita; test automatici, manifest, diff, commit e restore. Il Core funziona anche senza LLM. Fixture locale, niente caselle o scadenze vere. La prova completa LAB-17 include p7m, due computi deterministici indipendenti del termine, verifica MITL e restore; il primo prototipo non equivale alla prova completa. Nessun nuovo database o motore di workflow prima di un limite concreto.

B2. LAB-09/11/13/22/38/47/51: sullo stesso fascicolo sintetico, un Case Director e tre specialisti (analisi delle prove, ricerca giuridica, revisione difensiva), profili dal Brain, un solo harness iniziale qualificato. Un modello singolo come riferimento; confronto coordinamento nativo solo se utile e consentito, OpenCode/Claude/Codex secondo canale, piano e policy. Proposte con riferimenti alle fonti, disaccordo, nessun commit professionale. Verificare cambio esecutore, fonte mutata, arresto, errore e costo/quote; nessun Conductor autonomo, nuovo grafo o router appreso obbligatorio per il primo risultato. Conservare tutti i ruoli previsti per l'obiettivo finale, non ridurli a tre.

B3. LAB-14/15/30/31/34/43: stessa pratica, bozza Google Docs di prova; cinque proposte circoscritte, accettate/rifiutate/modificate e ambigue, originale immutato fino all'approvazione, verifica del diff finale, ID e permessi conservati. Plannotator candidato prioritario; review.json derivato. Non presupporre API suggerimenti disponibili; preservare requisito finanziato Word/task pane e qualificare round-trip e PDF. Nessun secondo editor se non colma un deficit dimostrato.

B4. LAB-07/12/32/33/41/42: prima scrivania minima, cronologia, prove, decisioni, stato incarichi, vista mobile, HTML stabile; confronto host nativo/MCP Apps e componenti dinamici solo su stessa fixture. Astryx/OpenUI/Archify sono candidature, non tre applicazioni da installare; Chrome DevTools MCP per collaudo visuale. Nessuna riscrittura del sito o pubblicazione implicita.

B5. LAB-14/18/24/48 e integrazioni pertinenti: estendere ingresso unificato a posta/PEC, vocali e WhatsApp di prova. Priorità funzione WhatsApp deliberata, percorso ufficiale Coexistence da verificare prima di gateway non ufficiali; non collegare numeri o caselle reali. eSAW/PCT, agenda, onboarding, offline documentale e tutte le 35 aree rimangono requisiti. Nessuna integrazione indiscriminata.

B6. LAB-19/20/21/23/25/26/35/36/37/49: inferenza su Apple Silicon quando hardware disponibile, non imporre modelli grandi al mini; oMLX candidato iniziale, Whisper/Docling e FTS5 come primi comparatori per capacità, Night Shift, sicurezza, backup e ripristino. NotebookLM non è prerequisito e la fase query dipende da disponibilità effettiva e condizioni. In parallelo eventuali benchmark sintetici sostenibili sul mini, non estrapolare misure a Mac Studio.

## 4. Regole di avanzamento

Non attivare simultaneamente tutti i LAB. Prima A0–A1 e B1 quando toolchain disponibile; A2–A3 con precedenza per l'autonomia, B2 dopo la fixture B1. Un incarico attivo per esecutore, una sola coda tecnica, esito verificabile con commit/versione e test. Ogni nuova dipendenza deve dichiarare funzione, alternativa eliminata, criterio di accettazione, costo, scope e rollback. LAB preesistenti conservano ID e criteri, sono sottoprove, non nuovi progetti; tabella completa di raccordo e tutte le 35 aree saranno oggetto della futura architettura preferenziale v1.0, da deliberare. Il presente piano non esaurisce tutte le prove finali. Le preferenze di strumenti non ancora approvate sono proposte di ordine di prova, non decisioni di acquisto o installazione. Il CANTIERE opera nei limiti del mandato già ricevuto; nessun dato professionale e nessun addebito LLM ulteriore a consumo. DPA e condizioni effettive prima dell'impiego professionale. Non usare dati o credenziali personali in repo, log o prove. Conservare dossier e rapporti originali. Il deposito non attiva automaticamente le chat.

## 5. Prima consegna attesa

Rapporto di installazione effettiva Linux, inventario e riavvio verificati, esito disponibilità Antigravity e canale di esecuzione ufficiale, successiva prova minima con sorgente, test e hash. Distinguere esecuzione manuale, automazione e autonomia C2–C5. Proseguire con le prove autorizzate senza coinvolgere lo Studio per passaggi documentali; richiedere intervento solo per accesso fisico, autenticazione, spesa o decisioni riservate. La DIREZIONE riceve evidenze e decide promozione, sostituzione o accantonamento, non i dettagli day by day.
