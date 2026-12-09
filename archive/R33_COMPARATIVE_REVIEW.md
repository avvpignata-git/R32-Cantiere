R33 | Rapporto di valutazione architetturale comparativa
Prodotto professionale e CANTIERE cloud · 8 dicembre 2026 · Parere indipendente
1. Decisione raccomandata
Per il prodotto sceglierei un Core autorevole piccolo (A01+A13): un solo scrittore, un archivio degli originali separato ma recuperabile insieme al database, un unico meccanismo per aggiornare le viste, una sola scrivania Frame e agenti sostituibili. È una scelta di responsabilità, non una difesa di Rust o SQLite. Ash/OTP/Oban/LiveView (A04) è lo sfidante che più può togliere codice proprietario; PostgreSQL con coda e ricerca nello stesso database (A07) è lo sfidante che più può accorpare infrastruttura. Nessuna delle due sostituzioni è ancora dimostrata nella configurazione completa.
Per il CANTIERE sceglierei C09 come ibrido minimale sopra C01: GitHub è la sola coda di lavoro, un esecutore cloud porta avanti ciascun tentativo, il Judge resta indipendente in Actions e la promozione riguarda esattamente il commit giudicato. Non costruire un Director generalista per aggirare un problema di accesso del worker. Separare il laboratorio dalle macchine e dai dati dello Studio.
Verdetto operativo: non migrare né sovrapporre piattaforme. Mettere i tre finalisti del prodotto davanti alla stessa verticale, e sciogliere prima il dispatch del laboratorio su un incarico sintetico. Questo rapporto indica discriminanti future: nessun test eseguito, nessuna modifica al dossier ufficiale, al ramo SCOUT o al repository.
2. Criteri e perimetro
Base: matrice R33 v0.2 allegata; R32 v0.9 e Piano 02 Cloud come contesto storico, non come vincoli di stack. Distinguo documentazione primaria, evidenza osservabile e inferenza progettuale. Le tecnologie citate nelle righe sono configurazioni alternative o componenti opzionali, non una distinta base cumulativa. Nessuna graduatoria numerica: non esistono misure uniformi di costo, affidabilità o prestazione. Per i progetti non selezionati, maturità, licenza puntuale e compatibilità di una specifica versione restano da accertare prima di qualsiasi adozione.
Prima si verifica che la soluzione conservi tutte le 35 aree, i 14 ruoli professionali, il Case Director per pratica, la tracciabilità e il controllo umano sugli effetti riservati. Poi si confrontano servizi e copie da mantenere, codice proprietario e raccordi, ripresa senza interventi, portabilità, qualità d’uso e costo complessivo. I requisiti non diventano automaticamente 35 moduli, 14 processi o 14 agenti sempre accesi. L’infrastruttura prevista è Mac Studio, due MacBook e due iPhone: niente Android o tablet. Offline significa consultazione selettiva e continuità ragionevole, non scrittura multi-master senza rete.
3. Matrice comparativa del prodotto


Alternativa
	Che cosa assorbe e dove costa
	Giudizio R33
	A01 • Core transazionale
	Un processo Rust/Axum/Tokio e SQLite/WAL. Archivio separato e viste derivate. Pochi servizi, buon ripristino; il dominio, i connettori e la regia minima restano da scrivere.
	Finalista, base della raccomandazione. Non costruire un secondo Core Python; usare eventuali parser nativi come esecutori.
	A02 • Frame-Native
	Il Frame è il modello professionale giusto. XTDB offre dimensioni temporali, Cozo interrogazioni relazionali/grafo; nessuno dei due dà automaticamente provenienza probatoria, visibilità o invalidazione.
	Assorbire il modello, non adottare un DB in più. Promuovere uno store alternativo solo se sostituisce davvero le interrogazioni e mantiene autorità e recupero.
	A03 • Actor-Frame
	OTP e virtual actors offrono supervisione e ciclo di vita, utili per un Case Director riattivabile. Un journal tecnico non stabilisce lo stato di PEC o altre operazioni esterne.
	Assorbire il principio di supervisione; i 14 ruoli sono identità operative, non 14 processi sempre accesi. Evitare mailbox e scheduler paralleli.
	A04 • Ash/OTP/LiveView
	Risorse, policy e interfaccia dichiarativa possono eliminare CRUD e coordinamento proprietario. Oban Lite per SQLite è documentato; la parità con altri engine non è presunta. Bridge Apple e nuove competenze pesano.
	Primo sfidante completo. Un solo DB, un solo audit e un solo motore di coda; aggiungere Reactor solo se toglie codice. Da scegliere se riduce il nucleo scritto in casa, non se moltiplica estensioni.
	A05 • Cortex differenziale
	Datalog/dataflow può aggiornare relazioni complesse senza ricostruire tutte le viste. Ritrattazioni, negazione, provenienza e costo di materializzazione sono il vero discrimine.
	Riserva per derivazioni pure e ripetute. Non usare il grafo inferito come archivio probatorio o fonte autorevole.
	A06 • Kernel estensibile
	WIT, WASM e contratti tipizzati separano trasformazioni portabili ed esecuzione. Introducono toolchain e runtime; non trasportano automaticamente integrazioni Metal, sistemi di firma o editor.
	Assorbire contratti e capacità esplicite; WASM solo per famiglie di trasformazioni pure che sostituiscano adattatori. Non prendere tutto lo stack.
	A07 • Database computazionale
	Postgres con un meccanismo durevole e ricerca interna potrebbe eliminare parti di coda e indicizzazione. SpacetimeDB e Convex offrono altri contratti reattivi; XTDB privilegia la temporalità.
	Secondo sfidante. Postgres con Absurd o pg_durable, non entrambi, solo se è l’unica autorità. SpacetimeDB/Convex/XTDB non sono drop-in e restano alternative autonome.
	A08 • Sistema operativo agentico
	Sale il riuso per sessioni, routing e desktop; scende il controllo se il fascicolo prende la forma della memoria del runtime. OpenFang upstream è archiviato, anche se il software documenta SQLite e Tauri.
	Escludere l’upstream come fondazione. Usare un harness mantenuto e sostituibile per compiti specifici; nessun fork senza manutentore e capacità dimostrate.
	A09 • Apple Native
	SwiftUI/XPC/GRDB rendono naturali alcune funzioni Apple; riscrivere tutta l’interfaccia e il dominio impone distribuzione e release aggiuntive, soprattutto se si mantiene anche il web.
	Priorità alle integrazioni native che tolgono attrito. Shell nativa solo se sostituisce, non duplica, l’esperienza corrente. Foundation Models/MLX non implicano copertura dei compiti o qualità in italiano.
	A09a • Apple/BEAM
	Componibile se il dominio Ash risparmia molto e la scrivania richiede integrazione nativa; il collegamento Swift–BEAM aggiunge diagnosi, versioni e isolamento da gestire.
	Riserva, da valutare dopo A04: non partire contemporaneamente da un nuovo Core e due client.
	A09b • Apple/Restate
	Virtual Objects possono assorbire attività durevoli, ma mantengono un server oltre al Core. Riprendere un passo non dice se un effetto esterno si è già realizzato.
	Riserva se il runtime elimina codice sufficiente e il Core conserva approvazioni ed esiti incerti; non per una normale coda.
	A09c • Apple/AgentScope
	Toolkit agentico componibile con shell nativa, ma aggiunge un runtime, librerie e isolamento lato Python.
	Eventuale esecutore separato; non portare insieme runtime, memoria e Judge nel prodotto.
	A10 • Compilatore delle intenzioni
	Un piano tipizzato evita parametri malformati e operazioni fuori contratto. Nessuna prova formale sostituisce l’approvazione professionale o certifica la correttezza dell’argomento.
	Assorbire schemi e controlli tipizzati in ingresso. Niente nuova DSL generale; non attribuire le capacità di un progetto a un omonimo.
	A11 • Blackboard persistente
	Buono come luogo di proposte e letture condivise. Se ogni agente scrive e si riattiva su cambiamenti, aumentano cicli, contention e ambiguità di autorità.
	Assorbire come proiezione e coda di proposte, non come regia emergente con scrittura libera.
	A12 • Ambiente autoriflessivo
	Pharo/GT e Unison suggeriscono strumenti ispezionabili; portare tutto il runtime e il formato in produzione aumenta irreversibilità e manutenzione.
	Usare il principio per ispezione e sviluppo, senza mutabilità invisibile in produzione.
	A13 • Kernel minimale
	Revisioni, invalidazione selettiva e UI leggera riducono stati duplicati. La variante diventa onerosa se somma journal, motori di query, policy e interfacce.
	Scelta in combinazione con A01: un solo meccanismo dopo commit, niente Salsa/Datalog/Cedar per impostazione predefinita.
	A14 • ECS relazionale
	Ottimo per aggiornamenti grafici o computazione temporanea, non offre automaticamente transazioni, permessi, temporalità e recovery.
	Escludere come Core. Eventuale dettaglio di implementazione di una vista, non inventario parallelo.
	A15 • Grafo computazionale
	Chiavi e dipendenze esplicite riducono il ricalcolo di viste e build. AI, risposte esterne e decisioni non sono funzioni pure.
	Assorbire invalidazione e riuso deterministico; niente secondo runtime incrementale. Non usare una cache come conferma di un effetto.
	A16 • Kernel sincrono
	Petri/Lustre o simili rendono leggibili transizioni e assunzioni; non sostituiscono ingressi, tracciabilità e persistenza.
	Riserva per modellare sequenze critiche, non linguaggio obbligatorio per l’intero prodotto.
	A17 • Interrogazione federata
	DataFusion/DuckDB o analoghi possono leggere indicizzazioni e fonti eterogenee, nei limiti dei connettori. Resta necessario controllare visibilità e cache.
	Riserva per analisi in sola lettura. Non aggiungere un secondo motore per riprodurre le viste interattive ordinarie.
	A18 • Autoevoluzione
	Competenze raffinate a partire da evidenze sono utili; apprendimento silenzioso, sessioni condivise e policy mutabili rendono il sistema non attribuibile.
	Assorbire proposte versionate, approvazione e ritiro; escludere auto-promozione e contaminazione fra pratiche e laboratorio.
	

Configurazione proposta e responsabilità
Core e dati. SQLite/WAL resta la scelta iniziale dietro contratti applicativi, non un vincolo eterno. Lo stesso Core è l’unico scrittore di stato professionale, versioni, relazioni, approvazioni, incarichi, termini validati ed esiti. Archive conserva originali immutabili, fonti e ricevute; Frame è il luogo di lavoro e la rappresentazione cognitiva, non un secondo archivio. Workspace contiene redazione e materiali di lavoro con versioni, mentre Company Brain contiene conoscenza e procedure dello Studio, senza travaso automatico dalla singola pratica. Dati del CANTIERE fisicamente separati. Backup API e backup dei blob formano una generazione coerente; Restic è trasporto opzionale, non garante della coerenza. Turso resta candidato embedded: la sua matrice di compatibilità vieta di presumere uno scambio trasparente della libreria. [F01–F02, F27]
Viste e lettura. Lo stesso Frame compone cronologia, questioni, prove, relazioni, lavoro e preparazione dell’udienza. Dal Core arrivano revisioni e invalidazioni selettive; vista e indici si ricostruiscono senza ricevere autorità. Riconnessione con controllo di revisione e visibilità; consultazione offline da una selezione autorizzata, datata, per MacBook o iPhone. Su iPhone uno strato nativo sottile è riserva se serve per l’affidabilità del salvataggio, senza introdurre una replica mutabile o una seconda interfaccia. WebKit non garantisce la permanenza in ogni condizione. WordCraft resta l’editor previsto; ritorno dalla versione e dal punto esatto dove l’integrazione lo consente. eSAW/PCT, PEC e Workspace restano collegati, non sostituiti per principio. [F05–F07, F13, F25, F28, F30]
Incarichi ed effetti. Il Case Director ordina il lavoro per pratica; i ruoli specialistici si attivano quando servono. Il contratto dell’incarico conserva scopo, versione, riferimenti, budget, autorizzazioni e risultati. I backend ricevono il minimo necessario, non i privilegi dei soci o l’intera cronologia. L’esecutore produce una proposta attribuita e il Core decide la scrittura; effetti riservati con approvazione umana e un esito incerto da riconciliare alla fonte anziché ritentare automaticamente. Non confondere idempotenza interna, ripresa del workflow e prova di un esito esterno. [F08–F10, F29]
Carichi e distribuzione. Mac Studio come apparato professionale principale. Consultazione e acquisizione corrente hanno capacità riservata; OCR, batch, export e inferenza non tengono aperte transazioni. Inferenza locale dove adatta; un modello cloud si usa soltanto nei limiti del trattamento autorizzato, senza ripiego automatico. Gli iPhone e i MacBook non sono nodi di calcolo necessari. La distribuzione MLX è documentata su topologie adatte, ma non basta a giustificare hardware aggiuntivo o traffico dei dati intermedi. [F13, F26]
Da sviluppare: semantica professionale, ingresso/provenienza, locator, collegamenti del Frame, autorizzazioni sugli effetti, riconciliazione, presentazione e adattatori strettamente necessari. Da acquisire o riusare: runtime e database, lettori, librerie di dominio generico, strumenti professionali, executor, backup. Da togliere: DMS duplicato, broker preventivo, database vettoriale autonomo, editor proprietario, più motori incrementali e procedure di handoff manuale. Un nuovo componente deve chiudere una lacuna o sostituirne uno, non convivere indefinitamente.
Come gli sfidanti possono vincere
A04 può superare la proposta se Ash elimina gran parte di CRUD, policy e transizioni e OTP/Oban assorbono la gestione dei lavori con un’unica persistenza. Tenere un solo audit: non sommare AshEvents, PaperTrail e journal custom per lo stesso fatto. Il costo nascosto è il dominio da scrivere comunque, l’isolamento dei tool e il ponte Apple. A07 può superarla se un unico PostgreSQL sostiene coda, ricerca e autorizzazioni senza secondo store operativo; Absurd e pg_durable sono alternative, ParadeDB è un candidato a sostituire un motore esterno, non un requisito. Restano da verificare coesistenza di estensioni, procedura di recupero, onere del server e comportamento sotto carico. Cozo/XTDB possono competere per porzioni del modello, non come duplicati. OpenFang è utile da studiare, ma GitHub indica archiviazione upstream il 7 dicembre 2026: non lo sceglierei come base mantenuta. [F03–F06, F09–F12]
4. Matrice comparativa del CANTIERE


Alternativa
	Beneficio e limite decisivo
	Giudizio CANTIERE
	C01 • Cloud GitHub
	Issues e PR come coda/traccia; Actions separa esecuzione e Judge. Il lavoro e il giudizio su PR #2 sono osservabili; il dispatch autonomo diretto non è ancora dimostrato.
	Base operativa, non secondo tracker. Un esecutore cloud per incarico.
	C02 • SOP LoopForge
	Primitiva utile: transizioni, checkpoint e passaggio umano. Il Compose documentato coinvolge l’accesso al daemon Docker; il modello di accesso non va ereditato per inerzia. [F16]
	Copiare il principio SOP, non la piattaforma. Riserva solo se toglie codice e rende isolamento, ripresa e costi più chiari.
	C03 • Symphony/OTP
	Supervisione e workspace isolati possono togliere logica di dispatch. La specifica ufficiale è Draft v1 e la reference è impostata su Linear. [F15]
	Riutilizzare il modello; niente Linear o servizio Symphony obbligatorio per far funzionare GitHub.
	C04 • HugAgentOS
	Promette riuso di competenze e replay. La Community Edition ha condizioni supplementari, non va considerata Apache 2.0 senza riserve; miglioramento causale non dimostrato. [F17]
	Ricerca separata, non motore di promozione o autoevoluzione del laboratorio.
	C05 • Multi-harness
	SuperQode espone standard fra strumenti; Agent OS qui è riferimento specifiche, non un gestore della coda. «Mission Control» richiede un upstream e una versione identificati. [F18]
	Riserva quando più esecutori servono davvero. Vietare due code, due bilanci o una seconda autorità sulle credenziali.
	C06 • Harness estensibile
	DeepSeek Harness/Cordis documenta estensioni in developer preview; una API dei plug-in non prova ripresa, controllo dei costi o gestione degli effetti. [F19]
	Esecutore sostituibile, come OpenCode/ACP se autorizzato; non rendere dipendenti i gate da un harness.
	C07 • AgentScope integrato
	Memoria, team e valutazione riducono alcuni adattamenti ma aggiungono un runtime e regole parallele; OpenJudge è consultivo, non prova indipendente deterministica. [F20]
	Riuso selettivo dei moduli, mai importazione dell’intero stack o sostituzione del Judge con un LLM.
	C08 • Intelligenza collettiva
	Hermes/Ultron ispirano estrazione di competenze da tracce. Il passaggio da risultati riusciti a conoscenza riusabile richiede attribuzione, approvazione e ritiro. [F21]
	Posticipare hub condivisi e apprendimento automatico. Tracce sintetiche separate dai dati professionali.
	C09 • Ibrido minimale
	C01 più i principi C02/C03/C05: una coda, un esecutore per tentativo, ricevuta portabile e Judge indipendente. Workflow del repo come contratto, non una piattaforma proprietaria.
	Raccomandato. Prima risolvere la capacità di prendere in carico realmente l’issue; sostituire il worker se il vincolo resta, non GitHub e Judge per riflesso.
	

Configurazione proposta e stato verificato
GitHub conserva incarico, revisioni, ricevute, PR e promozione. Il livello di dispatch traduce un incarico autorizzato in un tentativo isolato e registra ID, base/head, scadenza, budget, risultato e artefatti. Inizialmente un solo esecutore cloud per tentativo; un secondo fornitore si introduce se risolve un limite verificabile di accesso, costo o continuità. Gli ambienti sono effimeri e lavorano su dati sintetici o espressamente pubblicabili; Linux ARM64 per il percorso ordinario, ambiente macOS separato dove la compatibilità Apple conta. Il Judge legge regole da una base fidata, non configurazioni riscrivibili dal worker, e attesta versione, ambiente e risultato; eventuale revisore LLM è consultivo. La promozione controlla provenienza ed esatto SHA, senza aggirare approvazioni e risorse protette. [F14–F15, F22–F24]
Da sviluppare: solo il raccordo mancante tra issue, dispatch, ricevuta del tentativo, riconciliazione e passaggio al Judge. Da acquisire o riusare: GitHub, Actions, esecutore cloud, runner standard, comandi e lockfile del repository, regole di promozione, evidenze a durata limitata. Da non costruire: seconda coda, dashboard, broker, Company Brain del laboratorio, pipeline generale di autoevoluzione e replica permanente dell’ambiente produttivo. Prodotto e CANTIERE condividono forme di incarico, provenienza e controllo versione; non condividono database, segreti, autorizzazioni, modelli di runtime obbligatori o fascicoli.
Stato verificato: la PR pubblica n. 2 distingue tre unit test su Linux x86_64 dal Judge indipendente su Linux ARM64, che riporta cinque controlli riusciti sul commit d’integrazione 1083241. La stessa PR indica ancora da dimostrare il dispatch diretto dell’esecutore e riporta che il connettore chiedeva l’ambiente del repository. La PR è documentata come draft alla lettura. Queste evidenze delimitano ciò che è passato; non provano il collaudo di autonomia end-to-end, disponibilità permanente del worker o prontezza Apple. [F14]
5. Incertezze che possono cambiare la raccomandazione
Prodotto. Il rischio di A01 è scrivere troppo codice per politiche, coda e ricalcolo; quello di A04 è pagare un nuovo stack senza eliminare abbastanza codice e quello di A07 è gestire server ed estensioni per un carico che forse non lo richiede. Non c’è una misura comparabile del carico italiano, della qualità di handoff, della latenza su Apple, della continuità offline o del costo di recupero e aggiornamento. WordCraft bidirezionale, accessi ai canali, licenze di componenti scelti e trattamento da parte dei provider restano condizioni e non capacità acquisite. Prima della selezione di un eseguibile o servizio, registrare versione/commit, licenza e termini effettivi, architetture supportate, responsabilità di aggiornamento, cosa trasmette e cosa può ripristinare.
CANTIERE. Il problema immediato è la presa in carico autonoma attraverso l’ambiente del repository. Da chiarire anche quote e costi effettivi, chi può scrivere test e regole, come rilevare rifiuti e tentativi scaduti e quali eventuali condizioni obbligano a un secondo esecutore. Non dare per scontata la disponibilità continuativa di un ambiente Codex o l’esenzione da approvazioni per i trigger.
Economia della decisione. Contare per ciascun finalista processi da distribuire, archivi indipendenti, integrazioni bidirezionali mantenute, punti di aggiornamento e passi manuali di recovery; sommare costi di esecuzione, storage, licenze, supervisione e manutenzione. Misurare separatamente latenza interattiva, tempo alla prima risposta e throughput dei batch. Una prestazione dichiarata dal produttore non è una misura R33; una tecnologia nuova deve vincere al netto del suo costo di esercizio.
6. Verifiche minime proposte al CANTIERE, non eseguite
Prima E4 per eliminare l’incertezza del laboratorio; poi E1–E2 per il Core e il Frame; E3, E5 ed E6 come discriminanti trasversali prima dell’adozione. Usare il medesimo caso sintetico, senza materiali professionali, e confrontare solo configurazioni realmente concorrenti. Nessuna prova del fornitore sostituisce queste osservazioni.


Discriminante
	Oggetto minimo del confronto
	Criterio per decidere
	1 • Autorità, ripresa e originali
	Stessa verticale sintetica sui finalisti A01/A13, A04 e A07. Un risultato provato, uno con esito esterno incerto, un intervento del socio e ripristino di originali e record nella stessa generazione.
	Invalida chi perde la provenienza, riesegue alla cieca o ricostruisce una fonte da una cache. Poi contare servizi, codice, stati e passi di recupero. Non serve un sistema reale di PEC/PCT.
	2 • Frame e ricalcolo
	Fatto con due date attribuite, fonte sostituita, relazione ritirata, permessi mutati e vista offline congelata. Confrontare relazionale/invalidazione con eventuale grafo o incremento dichiarativo.
	Deve conservare fonte/versione, restrizioni e correzioni. Un motore aggiunto vince solo se elimina più ricalcoli e logica di quanto introduca, a parità di accesso.
	3 • Incarico e budget
	Un incarico sintetico passa fra due esecutori senza trasferire integralmente la chat; si ricostruiscono scopo, revisione, risultati intermedi, spesa e decisioni.
	Scartare il runtime che rende necessario duplicare il fascicolo o aggira controllo e budget; sostituibilità dimostrabile prima del multi-harness predefinito.
	4 • Pipeline indipendente
	Direzione del CANTIERE: usare il più piccolo incarico sintetico che separi dispatch, esecuzione, ripresa, giudizio e promozione. Giudizio negativo e cambi di SHA devono essere distinguibili.
	Il blocco dell’ambiente Codex è un ostacolo sul dispatch, non del Core. Solo il commit giudicato può essere promosso e il worker non può marcare il proprio risultato come valido.
	5 • Riservatezza e isolamento
	Controlli sui confini di lettura, salvataggio, egress, accesso a segreti e riesecuzione degli effetti; materiale completamente fittizio.
	Nessun agente si attribuisce permessi; i dati del laboratorio non eguagliano quelli professionali. Le autorizzazioni non sono istruzioni del modello.
	6 • Apple, continuità e costo
	Stesso carico misto su hardware effettivamente previsto: apertura/ripresa, PDF/WordCraft, analisi locale e copia selettiva offline. Distinguere prima risposta e generazione; confrontare web con integrazione nativa mirata.
	Cambiare shell o distribuire il calcolo solo se elimina un attrito o limite concreto, senza richiedere MacBook sempre accesi. Registrare oneri di rilascio, costo e tempo dei soci.
	

Fonti pubbliche e limiti di verifica
Collegamenti alle fonti primarie per i punti che possono cambiare il verdetto. I progetti dal nome ambiguo, i fork non identificati e le componenti promesse nella matrice non sono trattati come disponibilità verificate.
[F01] SQLite: backup a database aperto
[F02] Turso: matrice di compatibilità
[F03] AshSqlite: configurazione documentata
[F04] Oban: engine SQLite Lite
[F05] XTDB: system time e valid time
[F06] CozoDB: modello e backend
[F07] Salsa: computazione incrementale
[F08] Wasmtime: modello e confini di sicurezza
[F09] Absurd e PostgreSQL
[F10] Microsoft pg_durable
[F11] ParadeDB: ricerca dentro PostgreSQL
[F12] OpenFang upstream: archivio pubblico
[F13] Foundation Models framework
[F14] CANTIERE, PR 2: stato pubblico e limiti del risultato
[F15] OpenAI Symphony: specifica
[F16] Tencent LoopForge: repository, deployment e licenza
[F17] HugAgentOS: condizioni di licenza
[F18] SuperQode: interoperabilità documentata
[F19] DeepSeek Harness: stato e componenti
[F20] OpenJudge: progetto e perimetro
[F21] Hermes Agent: architettura
[F22] GitHub Actions: trigger e approvazioni
[F23] GitHub: regole su branch e promozione
[F24] Codex Cloud: ambiente e setup
[F25] SpacetimeDB: sottoscrizioni
[F26] Apple: inferenza distribuita con MLX
[F27] Restic: backup e snapshot
[F28] WebKit: persistenza, quota ed espulsione
[F29] Restate: passi durevoli
[F30] Feldera: motore incrementale