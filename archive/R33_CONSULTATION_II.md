R33 | Dossier direttivo
Architetture finaliste, vincoli e seconda consultazione indipendente
8 dicembre 2026 | Documento di consultazione, non decisione definitiva sullo stack
1. Regole direttive e perimetro di libertà
R33 è una riprogettazione libera del prodotto e del suo laboratorio. R30 non costituisce un capitolato funzionale inderogabile: è il parametro massimo dell'impegno richiesto a Fabiana Matteini, impegno che R33 deve preferibilmente ridurre. R31 e R32 hanno valore storico e conoscitivo, non normativo. Le 35 aree, i 14 ruoli e ogni precedente articolazione sono suscettibili di revisione. Il CANTIERE può sperimentare qualsiasi alternativa, ma non può adottare definitivamente deroghe agli Allegati A26 e B26 o al preventivo Matteini n. 22 senza previa autorizzazione di Unioncamere e, ove necessario, accordo scritto con il fornitore. Nessun agente può presumere ottenuta tale autorizzazione, assumere spese o alterare obbligazioni. La riduzione dell'impegno non equivale automaticamente a riduzione del corrispettivo pattuito a corpo, né legittima rendicontazioni difformi dalla prestazione effettiva.
Topologia professionale: Mac Studio M5 Max, 64 GB, SSD 512 GB secondo Allegato B; due MacBook Air M5, 32 GB, SSD 1 TB; due iPhone, nessun tablet o requisito Android. Mac Studio centro locale, continuità selettiva e calcolo opportunistico. I due monitor e l'UPS indicati nel finanziamento non sono espunti. Il CANTIERE vive in cloud, indipendentemente dalle postazioni professionali. Nessun fascicolo reale nel laboratorio; pseudonimizzazione prima delle elaborazioni non locali, controllo umano sugli effetti professionali, segregazione, integrità e tracciabilità. La compatibilità tecnica e contrattuale delle sottoscrizioni con esecuzione autonoma e programmatica deve essere dimostrata; non introdurre API a consumo o nuovi costi senza decisione esplicita.
2. Corpus documentale e controllo delle variazioni
Fonti originali nella cartella R32: PCR_OS_R30.pdf (ID 15o9XhMQgXDy4XArVJ32ghYrd3YbabGJ3); Allegato_A26_-_PCR_LEGAL.pdf (ID 1NM1ID2X2IskxcYOB6kGYyB0D_LVkjY-v); Allegato_B26_-_PCR_LEGAL.pdf (ID 1tGG57qPlsmU4fXTeiWVr0wbbML02BePP); Preventivo Matteini - sviluppo software.pdf (ID 1Oc32AvcdiOGFOcZ0I2UoOGafz7Twieci). Repertorio comparativo R33: documento ID 1iLA5RwJ3V3y8f9Tfn7MtwEZocwC7EN7wAuhfbcxONkc. La direzione deve consultare gli originali, non inferire i loro contenuti dai titoli o dalle versioni precedenti.
Preventivo 22 del 18 ottobre 2026: fornitura a corpo €22.000 oltre IVA, di cui F1 €5.790, F2 €4.570, F3 €3.640, F4 €4.060, installazione in loco €2.140 e correzione difetti per 24 mesi €1.800. Condizione sospensiva della concessione del voucher; termine due mesi da T0 concordato, successivo alla determina e disponibilità di specifica e risorse; SAL 30/20/20/30; consegna completa, collaudo con verbale congiunto, nessuna accettazione per silenzio. Token di realizzazione inclusi nei limiti pattuiti; modifiche di perimetro e compensazioni richiedono accordo scritto. Il fornitore è referente senior per architettura, validazione, checkpoint, eccezioni, integrazione e accettazione tecnica; lo Studio fornisce e valida regole di dominio, golden set, template, account, licenze e autorizzazioni.
Il dettaglio budget dell'Allegato B reca €32.254,96 beni e servizi strumentali, €2.000 consulenza e €500 formazione, totale €34.754,96 netto IVA. Questo valore va riconciliato con i campi compilati della domanda e con eventuali aggiornamenti amministrativi: non utilizzare il diverso importo ricordato nelle conversazioni come dato certo. Conservare Google Workspace Business Plus con Gemini, Simpliciter Business, hardware, monitor, UPS e servizi aggregatore nel controllo di conformità, senza presumere ammissibile la loro sostituzione. L'estrazione testuale dell'Allegato A non rende leggibili tutti i campi compilabili; la descrizione effettivamente presentata e gli importi della domanda richiedono riscontro visivo prima di presentare variazioni.
2.1 Matrice di conformità delle forniture


Fornitura
	Perimetro originale da confrontare
	Variazioni da qualificare
	F1 | €5.790
	Python/FastAPI, SQLite WAL, REST/SSE, identità, Command Registry, MITL, gate pseudonimizzazione, segreti, coda, hash-chain, backup e recovery.
	Cambio linguaggio/database/runtime; deliverable e prove di sicurezza.
	F2 | €4.570
	Anagrafica, conflict check, intake, PEC/email, fascicoli, termini deterministici, calendario, contatti, ingestion, OCR, scanner/Namirial, migrazione Workspace.
	Accorpamenti e modifiche dei flussi, connettori, nodo acquisizione e integrazione.
	F3 | €3.640
	OCR, entità, trascrizione, RAG locale, dossier pseudonimizzato, Simpliciter, sentenze, dispatcher, gateway, citazioni, agenti di miglioramento.
	Frame e nuovi agenti, routing, provider, ricerca ed evoluzione.
	F4 | €4.060
	Tre PWA, coda decisioni, schede, comandi, editor, cost tracker, add-in Word, portale cliente con quarantena e appuntamenti.
	SwiftUI o altre UI, diverso editor/add-in, eventuale modifica del portale.
	Installazione | €2.140
	Configurazione, messa in esercizio in loco e verbale.
	Riduzione del presidio mediante pacchetti e procedure riproducibili.
	Bug fixing | €1.800
	24 mesi, difetti riproducibili, vulnerabilità, backup, regressioni; segnalazioni in carico sino a risoluzione.
	Ridurre debito tecnico e diagnosi; non sopprimere unilateralmente copertura.
	Consegna e collaudo
	Repository, sorgenti, test, CI/CD, prompt, configurazioni, licenze, runbook, recovery, evidenze, verbale; diritti trasferibili dopo pagamento.
	Preservare prova delle prestazioni e accettazione; identificare deroghe.
	

3. Architetture finaliste del prodotto
Le candidature sono ricomposizioni delle esplorazioni, non graduatorie. Frame-Native indica un principio di rappresentazione; non prescrive un motore a grafo. L'autorità deve essere univoca, gli agenti non possono modificare autonomamente prove, policy o release, e ogni esito cognitivo deve avere provenienza, versione e dipendenze. Sono orientamenti da sottoporre a critica, non vincoli che impediscono alternative superiori.


ID / paradigma
	Stack candidato
	Acquisire e sviluppare
	Questione discriminante
	P01 | Apple Native
	Swift, GRDB/SQLite WAL, SwiftUI, Hummingbird, AnyLanguageModel; journal e outbox.
	Acquisire SDK e persistenza; sviluppare dominio, incarichi durevoli, intenti e Frame.
	Costo reale della durabilità proprietaria; test Linux e integrazione Apple.
	P02 | Dichiarativo
	Elixir/OTP, Ash, PostgreSQL, Oban, Reactor se necessario; SwiftUI.
	Acquisire risorse, policy, API, scheduler, supervisione; sviluppare dominio, ponte e UI.
	Risparmio netto rispetto a due ecosistemi; AshSqlite non equivalente ad AshPostgres; qualificare estensioni.
	P03 | Database-Durable
	DBOS + PostgreSQL, SDK da selezionare; SwiftUI.
	Acquisire esecuzione durevole, checkpoint e scheduling; sviluppare dominio, autorizzazioni, Frame e client.
	Confini transazionali, SDK effettivi e lingua del Core; valutare SQLite Python solo se supportato.
	P04 | Rust embedded
	Rust, SQLite, Cedar, UniFFI/XCFramework, SwiftUI; journal/outbox.
	Acquisire librerie, policy e ponte FFI; sviluppare dominio, durabilità minima e interfaccia.
	Costo FFI e compilazione contro testabilità Linux; GRDB non secondo writer; isolamento dei tool.
	P05 | Swift/Postgres durable
	Swift, PostgreSQL, Absurd oppure pg_durable; SwiftUI.
	Acquisire primitive DB-native; sviluppare SDK/adattatore Swift, dominio, Frame e registro intenti.
	Costo Postgres, licenze, SDK, privilegi, backup; confronto P01/P03. Strand/Temporal Swift in riserva.
	

3.1 Configurazione logica comune da verificare
Archive documentale immutabile con locator e hash; Frame permanente con fatti, allegazioni, prove, relazioni, contraddizioni, strategie, atti, annotazioni e attività; Workspace operativo; Company Brain con memoria metodologica segregata. Una sola autorità transazionale, eventuali proiezioni ricostruibili, frame.json esportabile senza doppia autorità. Computazione incrementale tramite dipendenze dichiarate, invalidazione selettiva, versioni di fonti, prompt, modello, skill e regole. Nessuna cancellazione automatica delle evidenze canoniche. Ruoli indipendenti dai modelli, identità persistenti ed esecuzioni temporanee, Case Director per pratica anche per gli atti; la composizione dell'organico resta rivedibile. Incarichi con obiettivi, capacità, budget, lease con fencing o altra garanzia di esclusione, checkpoint, esiti e revisione. Effetti esterni come intenti versionati, autorizzati sul contenuto esatto, con stato incerto e riconciliazione, senza ripetizioni cieche. Nessun runtime garantisce unilateralmente exactly-once presso destinatari non cooperanti.
Interazione: SwiftUI candidata per macOS/iOS, viste web incorporate per canvas complessi oppure PWA evoluta come sfidante; integrazione con WordCraft/Word, Google Workspace, eSAW e PCT senza imporre un nuovo editor. Occorre distinguere le possibilità effettive di integrazione dagli adattatori da sviluppare. Replica selettiva cifrata e proposte offline, no multimaster preventivo. Il passaggio dalle tre PWA e dal task pane previsti dal preventivo a una diversa superficie richiede valutazione di conformità e, se deroga, autorizzazione preventiva.
3.2 Tecnologie trasversali e riserve


Responsabilità
	Candidati
	Criterio
	Frame e retrieval
	SQLite/FTS5/sqlite-vec; grit; XTDB; mnestic/CozoDB; CortexDB; Graphiti/Zep; DataFusion/DuckDB.
	Prima relazionale con dipendenze; qualificare alternative embedded e bitemporali senza doppia autorità.
	Computazione
	CTE ricorsive, Salsa, DICE, Datalog/Ascent, egglog, FlowLog, DBSP/Feldera.
	Motore specializzato soltanto se risparmio misurato; output LLM versionati.
	Agenti e durabilità
	Oban, DBOS, Absurd, pg_durable, Restate, Temporal; Hail; AgentScope, Osaurus, MicroClaw, Plasmite, dsh/Cordis, Hermes.
	Separare identità, harness, runtime e stato; Restate in riserva; OpenFang controverso, non nucleo.
	Inferenza e routing
	AnyLanguageModel, Foundation Models, Core AI, MLX, oMLX, vmlx-swift, Ippon/Kettei, Reflex, AnyDecisionModel.
	Qualità italiana, budget, batching, SSD KV, privacy e limiti di backend; nessuna API a consumo implicita.
	Percezione
	Vision, WhisperKit, FluidAudio, AnySpeechRecognizer, MinerU, PaddleOCR-VL, Moonshine.
	Confrontare qualità, licenze e risorse; Vision nativo non eseguibile in microVM Linux.
	Sicurezza
	Cedar, SymCC/cvc5, policy come dati, XPC, App Sandbox, Apple Container, Wasmtime.
	Policy più gate applicativo; egress e mount da testare; sandbox non prova da sola la riservatezza.
	UX e connettori
	SwiftUI, App Intents, Spotlight, WKWebView, AG-UI/A2UI, tldraw, React Flow, Datastar; WordCraft, Google Workspace, eSAW/PCT, LawMCP, AnonyMCP.
	Confronto sulla medesima vista, ancore bidirezionali, portale e strumenti esistenti; verifica conformità.
	Continuità
	Snapshot firmati/cifrati, coda proposte; Loro, ElectricSQL, PowerSync, Zenoh/NATS/Iroh in riserva.
	Autorità unica; evitare bus e multimaster non necessari; test riconciliazione e revoca.
	Evoluzione
	Skill versionate in Git, HugAgentOS, Ultron, Hermes, LoopForge RSI, Plannotator Field Guide.
	A/B replay, gate di attribuzione, approvazione e rollback; nessun decadimento delle prove.
	

4. Architetture finaliste del CANTIERE
Il repository GitHub avvpignata-git/R32-Cantiere è la sede del patrimonio di codice, specifiche, prove e acquisizioni. Il Director governa obiettivi, incarichi, verifica e impedimenti; non è necessariamente un software proprietario. La configurazione non deve dipendere da Codex come unico esecutore. Il problema di associazione dell'ambiente Codex al repository è un caso di prova di sostituibilità, non una ragione per sospendere tutto il laboratorio. La funzione di Technology Scout è soppressa; nessuna duplicazione di direzione operativa. La nuova direzione sostituirà quella precedente quando ne sia accertata l'operatività.


ID
	Composizione
	Vantaggio potenziale
	Rischio da provare
	LAB-A
	GitHub + Symphony + esecutori intercambiabili + Actions.
	Supervisione e dispatch acquisiti; specifica versionata.
	Engineering preview, adattamento multi-harness e GitHub, revisione indipendente.
	LAB-B
	GitHub + LoopForge + esecutori intercambiabili + Actions.
	SOP, checkpoint, review e miglioramento; modalità locale ridotta da valutare.
	Docker socket, privilegi, signup, egress, MySQL, secondo stato e licenze; isolare host.
	LAB-C
	GitHub Issues/Actions + esecutori headless/ACP + coordinamento minimale.
	Minore infrastruttura; stato condiviso e indipendenza dai singoli esecutori.
	Attivazione effettiva con abbonamenti, resume, lease, quote e scheduling; non confondere pianificazione con esecuzione.
	

Livello Linux cloud: ambienti isolati, implementazione, test, analisi statica, simulazione dei guasti, review indipendente, verifica formale quando utile, replay e regressioni. Livello Apple cloud: compilazione SwiftUI e XCFramework ove pertinente, firma/distribuzione, integrazione XPC e Container. Verifiche fisiche di MLX, Foundation Models, memoria, iPhone e periferiche soltanto quando indispensabili; disponibilità e costi dei runner da verificare. GitHub Issues come stato operativo, branch e PR per risultati, lease o meccanismo equivalente, gate indipendenti, release firmata e promossa con autorizzazione. L'automiglioramento di skill e procedure avviene mediante esperimenti, regressioni e promozione governata, non modifica silenziosa della baseline.
5. Protocollo comune di qualificazione
Prima di qualsiasi sviluppo estensivo eseguire E0. Gli esperimenti successivi devono usare specifiche identiche, fixture sintetiche, versioni fissate e criteri dichiarati prima della prova. Misurare il lavoro di Matteini residuo in relazione alle prestazioni e al piano R30, non soltanto LOC o numero di servizi. Confrontare installazione, gestione delle eccezioni, integrazione, accettazione, bug fixing e manutenzione. Separare tempo degli agenti e presidio umano, costo delle licenze e costo dell'incarico completato. Nessuna soglia arbitraria di latenza, LOC o durata viene assunta come risultato.


Prova
	Specifica e comparazione
	Evidenze / gate
	E0 – Autonomia CANTIERE
	LAB-A/B/C, stessa issue sintetica, difetto deliberato, interruzione, indisponibilità Codex, sostituzione esecutore, review e rollback.
	PR e log verificabili; zero interventi nel percorso ordinario come obiettivo, isolamento e nessuna promozione non autorizzata; costo e interventi effettivi.
	E1 – Core durevole
	P01–P05, stesso workflow di acquisizione, incarico, autorizzazione ed effetto simulato; crash prima/durante/dopo ogni confine.
	Nessuna perdita silenziosa o duplicazione incontrollata; stato incerto e riconciliazione; LOC, dipendenze, tempi, oneri residui.
	E2 – Frame
	Fascicolo sintetico con documenti, locator, fonti, versioni, fatti incompatibili, revoca e rettifica; relazionale contro eventuali alternative.
	Provenienza, ricostruzione storica, invalidazione esatta, prestazioni misurate, ricostruzione indici, costo integrazione.
	E3 – Cognizione
	Ruolo identico fra harness e modelli; routing, qualità italiana, pseudonimizzazione, budget, concorrenza e uso abbonamenti.
	Contratti validi, identità e memoria segregate, qualità per compito, costo completato, compatibilità tecnica/contrattuale.
	E4 – Sicurezza
	Prompt injection, segregazione, revoca, egress, effetti senza autorizzazione, backup e ripristino.
	Nessun bypass osservato; verifiche formali dove pertinenti e test reali d'integrazione; log e controesempi.
	E5 – Apple/UX
	Stessa vista Frame nativa/web/ibrida, ancore documenti, continuità offline, periferiche, firma/distribuzione, modelli sul Mac Studio.
	Fluidità, latenza, memoria, capacità SSD, accessibilità, integrazione e costi di distribuzione; test fisici dove necessari.
	E6 – Evoluzione
	Due agenti migliorano una procedura su fixture identiche; confronto baseline e rollback.
	Replay, attribuzione del miglioramento, regressioni, approvazione e nessuna modifica silenziosa.
	E7 – Matteini/finanziamento
	Per ogni finalist, mappa R30 e F1–F4/installazione/bug fixing, quantità e natura del lavoro residuo, confronto A/B/preventivo.
	Impegno non superiore a R30; deroga registrata, motivata, autorizzazione preventiva Unioncamere e accordo scritto ove necessario; nessuna adozione difforme prima del via libera.
	

6. Seconda consultazione indipendente
I ricercatori devono confrontare le cinque famiglie finaliste del prodotto e le tre del CANTIERE; possono ricomporle o sostituirle motivatamente. Non devono difendere le proprie precedenti proposte, né assumere che i requisiti originari R30 vincolino il contenuto funzionale di R33. Devono esaminare le quattro fonti originali per stimare l'impegno Matteini e individuare ogni deroga a finanziamento e preventivo; non spetta loro autorizzarla. Il rapporto dovrà distinguere condizioni di ammissibilità, preferenze, verifiche documentali, stime e risultati sperimentali. Deve esplicitare make/reuse/adapt/discard per responsabilità, oneri di integrazione e piano di riduzione dell'impegno Matteini. Valutare capacità di sviluppo autonomo degli agenti, costo di esercizio, manutenzione, UX, sicurezza, robustezza, indipendenza, reversibilità e semplicità. Non compensare violazioni di vincoli con punteggi favorevoli. Produrre proposta preferita, alternativa seria, divergenze, falsificatori e prove minime; indicare eventuali nuove configurazioni superiori e condizioni di variazione da sottoporre a Unioncamere.
7. Stato delle evidenze
Le valutazioni ricevute sono documentali e teoriche; nessuna delle cinque configurazioni è collaudata. I rapporti divergono su OpenFang, Hail, AnyLanguageModel, CozoDB e altri stati di maturità. Verificare repository esatto, commit, release, licenza e advisory, senza confondere omonimi. Le stime di 800–1.500 LOC, latenza SQLite inferiore a 5 ms e TTFT inferiore a 5 s non sono risultati R33. La verifica formale non dimostra l'assenza di bypass nel software integrato. La presente consultazione non autorizza spese, variazioni del finanziamento, modifiche del contratto, promozioni o scelta definitiva dello stack.