---
title: R33 – Resilient Professional Environment
version: 2.0-context
as_of: 2026-12-12
status: Documento di continuità progettuale
scope: PCR Legal, CANTIERE R33
---

# R33 – Resilient Professional Environment
## Documento master di continuità progettuale | 12 dicembre 2026

### 0. Istruzioni per la ripresa in una nuova conversazione

Questo documento ricostruisce il progetto R33, le decisioni maturate fino alla mattina del 12 dicembre 2026, le ragioni delle modifiche strategiche, i vincoli, il lavoro del CANTIERE e le verifiche ancora da compiere. È un punto di ripresa autonomo, non una trascrizione letterale delle chat. Non sostituisce le specifiche integrali, i documenti finanziati, i sorgenti, le evidenze di test o il dossier architetturale precedente. Conservare le decisioni già approvate; le direttive più recenti prevalgono sulle precedenti in caso di incompatibilità. Non ricostruire arbitrariamente informazioni mancanti. Prima di dichiarare avanzamenti, leggere il repository e gli esiti reali delle prove. Prima di aggiornare un testo approvato, conservarne integralmente le parti non oggetto di modifica.

Il progetto riguarda PCR Legal, Studio di due avvocati, Carlo Pignata e Federica Cau. Il titolare desidera un ambiente professionale quotidiano semplice, elegante, stabile, specializzato, non un sistema da amministrare personalmente. La documentazione tecnica e le proposte devono essere precise, distinguere fatti, ipotesi e valutazioni, evitare tagli non richiesti e fornire fonti reali. Lo sviluppo deve proseguire autonomamente per risultati verificabili, non arrestarsi dopo ogni relazione.

**Decisione strategica vigente:** Google-first per anticipare l'operatività, senza obbligo di abbandonare Google. Il sistema proprietario serve a integrare, migliorare selettivamente e garantire continuità anche in caso di indisponibilità del fornitore. I modelli locali, se sarà disponibile il Mac Studio, sono risorse integrative quotidiane, oltre che alternative. Non duplicare inutilmente le funzioni già disponibili. Conservare la capacità concreta di sostituzione delle funzioni essenziali, non perseguire l'autosufficienza per principio.

**Priorità immediata:** costituire l'ambiente Workspace professionale e qualificare le nuove capacità agentiche Google, in parallelo con G0, acquisizione dei donatori Rust e sviluppo della prima sezione dell'harness. Il Frame autonomo resta differito; sono ammesse prove funzionali del fascicolo con Notebook su dati sintetici. Il patrimonio metodologico portabile nasce subito; il software avanzato del Company Brain può seguire. Sviluppo in cloud; CHUWI accantonato. Non attendere hardware, finanziamento o perfezionamento del prototipo Python per iniziare il kickstart.

## 1. Origine, evoluzione e obiettivo vigente

R33 nasce dall'evoluzione di BASIC/R31 e del CANTIERE R32. BASIC era una control plane unitaria per le due postazioni, con una finestra di lavoro che riunisse più assistenti, Drive, posta, agenda e attività, e con associazione fra cartella della pratica e progetto AI. La progressiva progettazione ha portato al concetto di ambiente professionale unitario, organizzato per pratiche, con organico specialistico, patrimonio metodologico comune, nucleo deterministico e integrazioni documentali. R33 non deve essere presentato ai consulenti esterni come una successione di cantieri o come una dipendenza dal finanziamento, salvo quando il riferimento sia necessario per gli specifici vincoli amministrativi.

Nella prima formulazione R33 puntava a un ambiente autonomo, basato su harness proprietario ricomposto, Core Rust e Frame JSON/HTML. Le ricerche successive su ArtCraft, ICM, Agent Skills, Agent Graph, Letta, OpenViking e le librerie Rust hanno mostrato la possibilità di acquisire parti consistenti del lavoro anziché riscriverle. Le ricerche del 12 dicembre sulle recenti innovazioni Gemini Notebook e Gemini Agent hanno suggerito un ulteriore cambiamento: acquisire anche capacità operative come servizi, non soltanto codice.

Il titolare ha espressamente precisato che la finalità non è necessariamente sostituire Google. Google può rimanere a lungo, anche stabilmente, il principale ambiente professionale, se soddisfa le esigenze dello Studio a condizioni ragionevoli. L'autonomia proprietaria è inizialmente anche un'ancora di salvezza contro aumenti di prezzo, riduzione delle quote, sospensione dell'account, indisponibilità, deprecazione di servizi e mutamento delle condizioni. Si sostituiscono le singole componenti quando esiste una superiorità o un vantaggio effettivo, conservando la possibilità di sostituire l'insieme delle funzioni essenziali. Il successo non si misura nella percentuale di prodotti Google eliminati.

La denominazione proposta e accolta nella conversazione è **R33 – Resilient Professional Environment**: ambiente professionale ibrido, evolutivo, multimodello e a sostituibilità permanente. La ricomposizione tecnologica, l'integrazione selettiva e la resilienza sono strumenti per la produttività, la qualità forense e la sostenibilità, non fini autonomi.

## 2. Architettura generale e due filoni concorrenti

### 2.1 Filone A: operatività anticipata (Google-first)

Costituire Workspace su pcr.legal, verificare Gemini Agent, Gemini Notebook, Minis, Workspace Studio e le applicazioni documentali. Realizzare una prima pratica sintetica operativa, con fonti, interrogazioni, cronologia, questioni, analisi, elaborati e specialisti. Sperimentare l'esperienza professionale prima di aver costruito tutto il software proprietario. Utilizzare i servizi già compresi negli abbonamenti quando funzionano, senza acquistare automaticamente prodotti Enterprise o capacità a consumo. L'ambiente corrente degli avvocati rimane operativo e distinto fino alla migrazione verificata.

### 2.2 Filone B: autonomia, integrazione e continuità

Proseguire parallelamente l'acquisizione dei donatori, il Core Rust, gli adapter ufficiali, l'harness proprietario, la suite Craft, i contratti del Frame e l'organizzazione portabile del Company Brain. Il sistema proprietario deve svolgere tre funzioni: (i) aggiungere capacità mancanti a Google, (ii) sostituire selettivamente le funzioni per cui offre vantaggi, (iii) garantire la continuità delle attività essenziali se il fornitore principale non è disponibile. Non è necessario replicare ogni funzione Google né riprodurne l'interfaccia.

### 2.3 Componenti logiche

| Componente | Responsabilità |
|---|---|
| Scrivania professionale | Interfaccia quotidiana, pratiche, documenti, comunicazioni, attività |
| Harness | Coordinamento cognitivo, conversazioni, agenti, contesto, incarichi, cooperazione |
| Company Brain | Patrimonio metodologico comune e portabile |
| Core Rust | Operazioni deterministiche, persistenza, integrità, azioni tipizzate |
| Frame | Rappresentazione canonica e navigabile della singola pratica |
| Archive e Workspace di pratica | Originali e materiali di lavoro |
| Google e altri provider | Servizi operativi e capacità cognitive sostituibili |
| ArtCraft e integrazioni | Strumenti professionali e primitive deterministiche |
| Mac Studio, se finanziato | Capacità locale integrativa e di continuità |

Le componenti sono responsabilità logiche, non necessariamente applicazioni o microservizi separati. Preferire un nucleo modulare semplice, con contratti comuni e senza duplicare archivi, motori o autorità dei dati.

## 3. Ambiente Google: risultati della ricognizione del 12 dicembre

La ricerca svolta nella chat ha riportato le seguenti capacità e annunci, che devono essere ricontrollati sulle fonti ufficiali e sul concreto account italiano prima di assumerli come disponibili. Non sono stati eseguiti test autenticati. Le date e le condizioni commerciali sono riferite alla ricognizione del 12 dicembre 2026, non garanzie per il futuro.

### 3.1 Gemini Notebook (già NotebookLM)

La ricognizione ha riportato la rinominazione in Gemini Notebook nel luglio 2026, l'introduzione di un computer cloud e di capacità agentiche nel giugno 2026, la generazione di siti interattivi nel novembre 2026 e ulteriori aggiornamenti dei modelli e della ricerca documentale il 9 dicembre. Le capacità riportate comprendono ricerca circoscritta alle fonti, scomposizione di quesiti complessi, ricerca sul web opzionale, elaborazione di materiali, esecuzione di codice, produzione e modifica di file, prosecuzione di elaborazioni in background. I formati da verificare includono DOCX, PDF, Markdown, JSON, XLSX, CSV, PPTX, SVG e rappresentazioni web. Le valutazioni del produttore sulla riduzione delle allucinazioni e l'aumento delle citazioni non sono collaudi forensi indipendenti. Le quote personali riportate erano relative alla capacità computazionale (1x gratuito, 2x AI Plus, 4x AI Pro, 20x/80x Ultra, con finestre e limiti settimanali); non equipararle a un numero certo di incarichi.

Impieghi R33: interrogazione di fascicoli, analisi di contraddizioni, cronologia, ricerca nelle fonti, preparazione udienze, analisi dei sopravvenuti, produzione di elaborati, estrazione JSON per il Frame, analisi del patrimonio metodologico e della documentazione del CANTIERE. Notebook può essere strumento ausiliario, motore cognitivo specialistico o parte di un'esecuzione agentica delegata. Non deve divenire l'unica rappresentazione della conoscenza della pratica. Verificare che gli output siano esportabili, che le citazioni siano riconducibili agli originali e che il contesto possa essere ricostruito fuori da Google.

Le API commerciali di gestione notebook e fonti sono state individuate; non è accertata un'interfaccia ufficiale completa per interrogazione cognitiva, generazione automatica di elaborati, esportazione dello stato o invocazione di tutte le nuove funzioni. La gestione delle fonti non equivale alla disponibilità delle funzioni agentiche attraverso API. È stata segnalata una possibile limitazione della ricerca Enterprise per notebook condivisi ma non posseduti: verificare su due utenti. Non fondare il prodotto su RPC interne, estrazione cookie o autenticazioni non supportate.

### 3.2 Gemini Agent, Minis e Workspace Studio

L'annuncio Google del 9 dicembre, secondo la ricognizione, descrive un agente professionale in grado di svolgere attività articolate attraverso applicazioni Workspace, con elaborazioni persistenti, attività programmate e approvazioni. I Minis sono agenti specialistici personalizzabili con identità, competenze e risorse; alcuni agenti di gruppo possono avere identità Workspace dedicate. Workspace Studio è il candidato per automazioni dichiarative ordinarie. La disponibilità è progressiva, differente secondo piano e regione. Verificare accesso effettivo in Italia e in una nuova organizzazione, condizioni per account personali e professionali, possibilità di esportare configurazioni, stato e risultati. Non assumere che tutte le capacità annunciate siano già accessibili.

La ricerca ha distinto Gemini Team Standard/Premium da Gemini Enterprise Standard/Plus/pay-as-you-go. È stata riportata l'inclusione di una formula Gemini Team Standard in Workspace e una differenza fra Starter (agente autonomo web/mobile) e Standard/Plus (anche integrazione nelle applicazioni). Da accertare concretamente. L'annuncio riportava disponibilità di Claude Opus/Sonnet 5.5 e futura anteprima OpenAI; i modelli terzi in Gemini Team risultavano a consumo, non compresi nelle quote ordinarie. Non attivare fallback a consumo senza deliberazione. La presenza dei modelli commerciali in Google non sostituisce G0.

### 3.3 Integrazioni ufficiali e astrazione degli esecutori

R33 deve distinguere modelli, harness esterni, motori specialistici, agenti esterni e strumenti deterministici. Un Evidence Analyst è una identità professionale, non una sessione Gemini, e può utilizzare Notebook, un agente esterno, Claude, GPT o risorse locali. Valutare adapter esecutivi oltre agli adapter cognitivi, senza costruire un sottosistema separato per ciascun protocollo.

| Protocollo/canale | Ruolo |
|---|---|
| MCP | Accesso a strumenti e risorse |
| A2A (Agent2Agent) | Delegazione e interazione fra agenti |
| ACP (Agent Client Protocol, secondo implementazione) | Interazione con harness compatibili |
| API REST e JSON-RPC ufficiali | Operazioni dei servizi e sessioni |
| StreamAssist | Richiesta a determinati agenti registrati in Gemini Enterprise, secondo documentazione |

La ricerca ha individuato registrazione e richiamo di agenti A2A in Gemini Enterprise e StreamAssist con `agentsSpec` per determinati agenti e procedure. Non è accertata la disponibilità degli stessi endpoint nei piani Workspace ordinari, né la possibilità per Minis di invocare direttamente endpoint locali. Un adapter può essere utilizzato dal coordinatore R33 indipendentemente da ciò che Google può richiamare nativamente.

### 3.4 Prove funzionali Notebook e Agent (fixture comune sintetica)

| ID | Prova |
|---|---|
| N01 | Analisi probatoria e contraddizioni |
| N02 | Cronologia con riferimenti verificabili |
| N03 | Estrazione JSON conforme a un contratto di prova |
| N04 | DOCX conforme alle istruzioni PCR |
| N05 | Revisione circoscritta, senza alterazioni indebite |
| N06 | Documento sopravvenuto e aggiornamento selettivo |
| N07 | Sito interattivo di consultazione della pratica |
| N08 | Invocazione ufficiale dall'esterno, se disponibile |
| N09 | Esportazione e recupero dei risultati fuori da Google |
| N10 | Prosecuzione con GPT o Claude |
| N11 | Quote, latenza e addebiti effettivi |
| N12 | Ripresa dell'incarico e degli elaborati |
| N13 | Condivisione fra due avvocati e limiti di proprietà |

Confrontare con harness e altri modelli sugli stessi materiali: completezza, precisione dei locator, fedeltà delle citazioni, fonti contrarie, omissioni, qualità professionale, facilità di revisione, formati, operazioni manuali e costo. I test possono essere svolti prima del Frame autonomo, mediante fixture e contratti minimi. Non importare dati professionali veri nel CANTIERE.

### 3.5 Fonti e piste da riaprire

- Gemini Notebook, capacità agentiche: https://support.google.com/gemininotebook/answer/16179559
- Annuncio recente su qualità e velocità: https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/
- Gemini Agent e Minis: https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace
- Workspace: https://workspace.google.com/intl/it/
- Google Cloud: documentazione ufficiale Gemini Enterprise, Notebook for business, Agent Platform, A2A, StreamAssist, regioni, billing e licenze, da ritrovare e verificare prima di ogni deliberazione.
- Piste di ricognizione non ufficiali: https://github.com/teng-lin/notebooklm-py ; https://github.com/Rafaspaziani/notebooklm-mcp ; https://github.com/mulyg/notebooklm-mcp . Non sono adapter qualificati né autorizzazione a utilizzare interfacce private.

## 4. Capacità cognitive locali: Mac Studio e ambiente ibrido

Il finanziamento e l'acquisto del Mac Studio non sono dati acquisiti. Se sarà disponibile la configurazione prevista con 64 GB di memoria unificata, il Mac Studio sarà un acceleratore cognitivo quotidiano, non soltanto un computer di emergenza. Può assorbire elaborazioni ripetitive, ridurre consumi cloud, offrire trattamento locale e sostenere attività notturne. Non attendere il finanziamento per il kickstart Google.

| Livello | Funzione |
|---|---|
| L0 | Codice deterministico Rust/ArtCraft: parsing, hash, validazioni, conversioni, operazioni tipizzate |
| L1 | Modelli locali qualificati: OCR ove ML, trascrizioni, classificazione, estrazione di entità, embedding, retrieval, analisi preliminare, incarichi adeguati |
| L2 | Modelli remoti e servizi specialistici: ragionamento complesso, elaborazioni avanzate, confronto e revisione indipendente |

Il routing deve considerare qualità professionale, riservatezza, quote, latenza e costo. Non degradare silenziosamente la qualità per risparmiare token, non eludere limiti dei provider. Preferire L0 quando sufficiente, L1 per le attività qualificate, L2 quando necessario; escalation esplicita e continuità dello stato. Non vincolare permanentemente uno specialista a un livello o modello. Un agente può combinare più risorse durante un incarico. Tutti attingono allo stesso patrimonio della pratica, senza memorie concorrenti.

Candidati runtime: MLX/MLX-LM, oMLX, llama.cpp, alternative da qualificare. Modelli piccoli specializzati, intermedi, più grandi quantizzati, embedding, multimodali, Whisper/derivazioni. Non scegliere ora un modello preciso destinato a divenire obsoleto prima dell'acquisto. Misurare qualità italiana e giuridica, memoria reale di pesi e KV cache, contesto, concorrenza, throughput, energia, latenza e gestione dei carichi. Non dedurre la capacità effettiva dai soli GB di RAM. Eventuale elaborazione opportunistica sui MacBook quando collegati e inattivi, senza complicare la gestione. Verificare integrazioni ufficiali Google; se non disponibili, R33 orchestra separatamente i due ambienti.

## 5. Harness proprietario: funzioni e confini

L'harness conserva la responsabilità professionale e l'indipendenza dell'organizzazione del lavoro, anche quando delega l'esecuzione a servizi esterni. Non deve replicare integralmente ChatGPT, Claude, Antigravity o un ambiente generalista. Interfaccia stabile e specializzata; niente menu per immagini, siti o funzioni estranee alla professione salvo utilità concreta. Funzioni iniziali: progetto permanente per pratica; conversazioni persistenti e ricercabili; cambio modello senza copia-incolla; secondo parere; risorse documentali; incarichi persistenti; organico specialistico; Company Brain utilizzabile; accesso dalle due postazioni. Il lavoro già svolto in Google non deve andare perduto quando vengono introdotte componenti proprietarie.

Quattro motori logici: Provider Engine (modelli ed esecutori), Context Engine (costruzione e navigazione del contesto), Procedure Engine (procedure dichiarative), Execution Core (persistenza, ripresa, operazioni deterministiche). Separare identità dell'agente, incarico, sessione, modello, harness, esecutore e strumenti. Il motore proprietario deve poter essere affiancato o sostituito per parti, senza imporre un'interfaccia commerciale in evoluzione continua.

Quattro modalità operative: conversazione libera senza grafo; incarico specialistico con ruolo e contratto minimo; procedura strutturata con grafo, revisione e intervento umano dove necessario; attività deterministica L0. Il router può suggerire l'escalation contestuale o procedurale, senza imporre burocrazia alle attività esplorative. Non convocare l'intero organico per ogni operazione. Preservare indipendenza delle verifiche critiche, limitare chiamate superflue e scegliere l'esecutore appropriato. Per la ripresa conservare incarico, elaborati, fonti, questioni irrisolte e stato utile, non pretendere accesso al ragionamento interno non esposto dal modello.

## 6. G0: accesso ai modelli e abbonamenti

Obiettivo: qualificare l'utilizzazione ufficiale delle quote comprese negli abbonamenti effettivamente utilizzabili per sviluppo e regime professionale. Distinguere accesso interattivo, CLI/SDK, API, piano e billing. Un test consumer non dimostra equivalenza business. G0 resta prioritario e parallelo al kickstart Google e alle acquisizioni; non fermare gli altri filoni quando manca un'autenticazione.

| Provider | Canale da qualificare |
|---|---|
| OpenAI | Codex App Server, Sign in with ChatGPT, account/read e rate limits secondo versione |
| Google | Antigravity CLI, ACP, autenticazione ufficiale; Gemini Agent/Notebook/Enterprise secondo piano |
| Anthropic | Claude Code CLI, Agent SDK, Team/crediti inclusi secondo condizioni |
| xAI | Grok Build, ove utile e consentito |
| Altri | OpenCodeGo, eventuali adapter API autorizzati; GLM business/DPA da verificare |
| Locali | Runtime Mac Studio, dopo disponibilità |

Procedura per ogni provider: verificare documentazione ufficiale e condizioni d'uso, binario e protocollo effettivi, login ufficiale personale, piano, modello realmente servito, prompt sintetico minimo, streaming, cancel, ripresa, quota T0/T1 ove visibile, eventuale addebito separato e restrizioni. Non usare fallback a consumo; rimuovere variabili API dall'ambiente di prova e controllare anche la configurazione reale di billing. Quota invariata dopo un prompt non prova zero addebiti (granularità e ritardi). Registrare NON OSSERVABILE quando necessario. Mai segreti in repository o log, mai estrazione token o condivisione credenziali, mai bypass di limiti o termini. Richiedere all'avvocato solo login o acquisto indispensabile, con passaggi minimi, non comandi di compilazione o amministrazione di macchine.

Riferimenti da verificare: https://learn.chatgpt.com/cookbook/articles/sign-in-with-chatgpt ; https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan ; https://code.claude.com/docs/en/legal-and-compliance ; https://antigravity.google/docs/faq/ ; https://x.ai/news/grok-build-cli .

## 7. Organico specialistico

Organico permanente di tredici identità, attivate quando servono, non tredici processi sempre accesi. Case Director temporaneo per ogni pratica, responsabile della continuità complessiva, compresi gli atti; nessun Act Director separato.

| Ruolo | Responsabilità |
|---|---|
| Chief of Staff | Coordinamento generale |
| Secretary | Organizzazione e assistenza operativa |
| Evidence Analyst | Analisi documentale e probatoria |
| Legal Researcher | Ricerca normativa e giurisprudenziale |
| Legal Strategist | Strategia |
| Act Writer | Redazione |
| Act Reviewer | Revisione dell'elaborato |
| Defence Reviewer | Coerenza difensiva e aspetti processuali |
| Devil's Advocate | Confutazione indipendente |
| Source Validator | Riscontro delle fonti |
| Style Editor | Conformità linguistica e stilistica |
| Document Formatter | Impaginazione |
| Document Controller | Completezza e integrità documentale |

Le identità e le competenze devono essere rappresentate esternamente al codice, portabili fra Minis, harness proprietario, Claude, GPT, Gemini e modelli locali. La delegazione non trasferisce l'autorità sulla pratica. Council, lavoro parallelo, dissenso indipendente e Night Shift sono capacità utilizzabili quando utili, non obblighi per ogni task. Source Validator e Devil's Advocate devono mantenere indipendenza; il Defence Reviewer ha responsabilità distinta. Le decisioni, i contributi e i dissensi degli agenti possono essere conservati nella misura utile a lavoro, ripresa e verifica; non costruire uno storico sistematico delle decisioni degli avvocati.

## 8. Company Brain, ICM e Skill Factory

Il patrimonio professionale deve nascere indipendente fin dall'inizio, anche se la gestione avanzata proprietaria viene differita. Markdown/YAML leggibili, metadati strutturati, versioni, digest, riferimenti, responsabilità e formati portabili. Comprende identità degli specialisti, regole PCR, modelli, metodologie, istruzioni, skill, procedure, checklist, tecniche di ricerca e analisi. Distinguere dati della singola pratica da conoscenze generalizzabili. Nessuna auto-generalizzazione silenziosa da materiale professionale. Gli avvocati devono poter modificare il patrimonio senza conoscere Rust; utilizzare eventualmente NoteCraft come editor/navigatore, non come secondo Company Brain.

ICM (Interpretable Context Methodology) propone risorse organizzate gerarchicamente, con navigazione progressiva invece di riversare tutto il patrimonio nel prompt. Risorse mandatory (caricamento iniziale), required (consultazione verificata prima dell'output), discoverable (accesso mediato), forbidden (estranee/non accessibili). Strategie: A caricamento integrale autorizzato; B selezione centralizzata; C contratto vincolante + navigazione progressiva; D mappa iniziale + navigazione autonoma con invarianti. Valutare ibrido adattivo C/D, non predeterminare vincitore. La mera lettura non prova comprensione o causalità. Separare documenti probatori non fidati dalle istruzioni. Budget dinamico per incarico/modello, contabilizzare payload realmente trasmessi e letture effettive.

I cinque livelli ICM (L0 identità/mappa, L1 routing, L2 contratto di fase, L3 riferimenti/factory, L4 elaborati) non coincidono con i tre livelli cognitivi R33 né con i sette livelli gerarchici contestuali originari. Questi ultimi non sono stati ricostruiti integralmente: recuperarne la specifica, senza inventare equivalenze. ICM Architect propone cartelle con funzione unica, AGENTS.md conciso, CONTEXT.md con input/processo/output/controlli, navigazione per indici generati, pattern sequence/shelf/catalog, factory separata dai prodotti. Non equiparare link checker a controllo di sicurezza. La ricerca scientifica ICM (https://arxiv.org/abs/2603.16021v2) riporta riduzioni per singola fase rispetto a contesto integrale, non prova una riduzione equivalente di costo totale né qualità forense. Repository: https://github.com/RinDig/icm-architect ; https://github.com/RinDig/Interpretable-Context-Methodology ; https://github.com/agentskills/agentskills .

Nove entità di contratto sperimentale: AgentDefinition (identità, ruolo, mandato); SkillDefinition (versione, digest, provenienza, licenza); ProcedureDefinition (grafo tipizzato); ContextContract (classi delle risorse e incarico); ContextSnapshot (versioni, identità pratica/task, budget, digest); ContextNavigator (list/read/search mediati); ContextManifest (accessi effettivi, risorse, payload, versioni); ProfessionalPatch (base, prima/dopo, motivazione, locator, revisioni, versione); IntentLedger (ripresa e riconciliazione delle operazioni esterne). Non costituiscono necessariamente nove servizi o tabelle separate.

Agent Graph consente procedure dichiarative: condizioni tipizzate, niente eval arbitrario, guardie, passaggi specialistici, fork/join, dissenso, sospensione, gate umano e commit. Iniziare con poche procedure professionali reali: ricerca, analisi documentale, redazione, revisione, confutazione. Una procedura esemplificativa: guardia su snapshot e regole; Act Writer propone patch; Source Validator, Defence Reviewer e Devil's Advocate ricevono la bozza reale e operano indipendentemente; raccolta delle valutazioni; approvazione/rifiuto del preciso contenuto; applicazione deterministica della modifica approvata. Il rifiuto non genera retry automatico. Non impedire l'analisi di una fonte non verificata; impedirne l'uso come fondamento documentato verificato.

Skill Factory: principio edit-source. Quando una correzione ricorre, individuare la causa metodologica, proporre miglioramento della skill, testare con fixture e golden tests, approvare la nuova versione prima dell'uso. Le istanze in corso mantengono le versioni fissate o sono esplicitamente riesaminate, senza mutazioni silenziose. GEPA/gepars, BAML, Cedar e strumenti di valutazione sono candidati, non requisiti autonomi. La Skill Factory avanzata non deve ritardare il primo prodotto. Evitare cinque archivi differenti per ICM, Letta, OpenViking, Agent Graph e GEPA: una sola organizzazione canonica, con eventuali adattamenti.

## 9. Frame della pratica, Archive, Workspace

Il Frame resta la componente professionale distintiva del progetto, ma la sua implementazione autonoma è differita. Il kickstart può sperimentarne le funzioni mediante Notebook e rappresentazioni interattive su dati sintetici. L'harness deve essere predisposto fin dall'inizio a lavorare con il futuro Frame, senza anticiparne lo sviluppo completo.

Il Frame è una rappresentazione JSON, con vista HTML/app interattiva ordinaria, non un mero riepilogo o una modalità riservata all'udienza. Deve consentire a umani e agenti di navigare, consultare e lavorare sul patrimonio della pratica. Dimensioni: soggetti, cronologia, documenti, evidenze, allegazioni, fatti, questioni, argomentazioni, strategie, atti e paragrafi, note, incarichi, scadenze. Collegamenti reciproci, riferimenti stabili e doppio collegamento locale/remoto quando utile. Da un paragrafo dell'atto si risale a tesi, questione, allegazioni, evidenze e fonti; da un fatto si risale all'originale e alle elaborazioni che ne dipendono.

| Ambiente | Responsabilità |
|---|---|
| Archive | Originali, provenienza, hash, acquisizioni e versioni immutabili |
| Workspace della pratica | Bozze, proposte, analisi, lavori in corso |
| Frame | Rappresentazione strutturata canonica della pratica |
| Company Brain | Patrimonio professionale comune |
| Conversazioni | Elaborazioni e interazioni cognitive, non memorie concorrenti |

Distinguere fatto documentato, allegazione, citazione testuale, parafrasi e inferenza. Locator Engine: identità dell'originale `archive_sha256`, percorso strutturale, testo verbatim esatto, hash della porzione, versione; verificare la corrispondenza reale. Un hash da solo non prova l'interpretazione o la dipendenza causale. Sopravvenienze: invalidazione selettiva delle elaborazioni dipendenti, senza rigenerazione indiscriminata della pratica né modifica silenziosa del testo approvato. L'originale resta integro.

L'autorità fisica JSON/SQLite non è definitivamente deliberata. Preferenza tecnica: unica autorità transazionale e rappresentazione JSON completa e aggiornata, senza due archivi indipendenti sincronizzati. Conservare l'obiettivo del Frame JSON/HTML; non trasformarlo senza deliberazione in mero export occasionale. Contratti minimi ora, decisione fisica quando riprende il Frame. Notebook Sites può servire per prototipi e apprendimento della UX, non è già il Frame proprietario.

## 10. Core Rust, operazioni deterministiche e controlli

Indirizzo: `r33d`, monolite modulare Rust, SQLite/WAL, interfacce tipizzate, REST/SSE quando appropriati, catalogo delle azioni comune a UI, CLI, MCP e agenti. SwiftUI/AppKit per l'ambiente Apple, con possibilità di ospitare HTML. Evitare infrastruttura distribuita non necessaria, duplicazione dei database, event sourcing obbligatorio e complessità di amministrazione. Separare operazioni interne transazionali dagli effetti esterni. Outbox/IntentLedger per idempotenza, lease/fencing, esito incerto e riconciliazione, soltanto nella misura necessaria alle operazioni reali. Un worker scaduto non deve poter mutare stato, neppure prima del subentro di altro worker; acquisizione e completion atomiche con stato, proprietario, token e tempo verificati; nessuna ripetizione cieca degli effetti esterni. Qualificare primitive esistenti prima di riscriverle.

Il MITL è il controllo dell'avvocato per operazioni professionali rilevanti: invii PEC, depositi, firma, scadenze e modifiche a testi già approvati secondo il mandato. Bozze, ricerche, analisi e proposte possono essere autonome; l'applicazione di una patch approvata è deterministica e vincolata al preciso contenuto e alla revisione. Non riscrivere automaticamente un testo approvato, non reinserire proposte rifiutate. Non imporre approvazioni per ogni operazione interna. Il titolare ha escluso espressamente due requisiti di prodotto: gestione amministrativa delle autorizzazioni e conservazione sistematica della storia delle decisioni degli avvocati. Non reintrodurli con altri nomi. Restano necessari isolamento fra pratiche, protezione dei dati, prevenzione di operazioni indebite e conservazione dello stato utile al lavoro degli agenti.

## 11. ArtCraft, NoteCraft e ricomposizione documentale

ArtCraft è sia patrimonio di primitive acquisibili sia possibile alternativa agli strumenti documentali Google. Non è necessario usare tutte le applicazioni o incorporare integralmente la UI egui. WordCraft per documenti e DOCX, PdfCraft per PDF, MailCraft per posta (da qualificare), GridCraft per tabelle e dati contabili/probatori, FigCraft per design e interfaccia, Craft-libs per primitive condivise. Eventuali altre applicazioni, DeckCraft incluso, solo se utili. REA e Craft Anything sono candidati come strumenti di sviluppo, ricostruzione e acquisizione, non necessariamente runtime del prodotto. Misurare codice recuperabile, test, licenze, dipendenze, residuo da scrivere. Non assumere maturità dalle stelle, non escludere genericamente per immaturità senza evidenze. Approfondire genealogia, fork, cloni indipendenti e commit unici.

ArtCraft L0: catalogo comandi headless come grammatica operativa comune, con intenti tipizzati, precondizioni, esiti, controlli e applicazione deterministica. Interfaccia e agenti usano la stessa primitiva. Le eventuali policy Cedar sono circoscritte alle necessità reali, non un sistema amministrativo di autorizzazioni. WordCraft/PdfCraft contribuiscono al Locator Engine. Crate candidati `craft-doc`, `craft-docx`, `craft-docpath`, `craft-pdf`, `craft-opc`, `craft-xml`, `craft-smime`, `craft-ber`, `craft-cms`, `craft-sqlite`, `craft-pst`, `craft-proof`, altri da qualificare individualmente. Non confondere craft-proof (correzione linguistica) con prove crittografiche. WordCraft: modelli documentali, DOCX, documenti binari, layout, rendering, engine, MCP. PdfCraft: comandi e primitive di rendering/estrazione, eventuali Hayro/XFDF/XFA. GridCraft/DuckDB per tabelle; test di resa visiva e impaginazione; Typst candidato. Non pretendere equivalenza fra applicazioni Craft e server collaborativi Workspace.

### 11.1 NoteCraft (nuova pista)

Repository verificato staticamente: https://github.com/AlienTechSoftware/notecraft . Progetto indipendente da Storytold/ArtCraft, presente fra le applicazioni comunitarie secondo la ricognizione. Ricostruzione clean-room dell'esperienza OneNote, Rust, cartelle e file ordinari, notebook/sezioni/pagine/sottopagine, `index.md` o `index.html`, risorse relative, metadati e identificativi, ricerca, diagrammi Mermaid, pagine composite, annotazioni, dettatura locale, import OneNote, CLI e MCP stdio, catalogo comune dei comandi. Nessun server NoteCraft necessario per la conservazione. Il README descrive anche funzioni incomplete o non qualificate; non assumere piena maturità o collaborazione concorrente sicura.

Manifesto letto: v0.0.34, licenza workspace MIT OR Apache-2.0, Rust 1.95; SHA blob Cargo.toml `ae8351061414c27d34bc86f0ceb5afedad110afc`, README `68f5e60d0b7142cdbfd6808af7228c4f799f1fee`, skill `SKILLS/nc-dom-ser/SKILL.md` `3cda3dfac0d85d416382ab9a698c82d9d434dfa5`. Sono identificativi di blob, non commit qualificati. Crate: notecraft-model, formats, store, engine, search, mcp, diagram, ocr, import, text, ink, math, voice-core/runtime. Separazione dal livello UI egui dichiarata. Specifica nc-dom-ser: parità strutturale, semantica e visuale Markdown/HTML, modello a blocchi, proprietà della pagina, risorse relative, test round-trip. Questi sono candidati per editor/navigatore Company Brain, blocchi e viste Frame, diagrammi, ricerca e manipolazione deterministica. NoteCraft non contiene la semantica giuridica di R33 né deve diventare secondo archivio canonico. Qualificare singoli crate, licenze transitive, dipendenze vendorizzate, sicurezza dei parser, concorrenza, round-trip e assenza di perdite. Non assumere che una cartella sincronizzata sia un backup indipendente.

## 12. Altri donatori e metodo di acquisizione

| Funzione | Piste |
|---|---|
| Harness e provider | AnyAgent, Happy Agent, Agent Harness, Roy, OpenCode, OpenClaw, Hermes, OpenMausBot, Kwant, DeepSeekBot/Harness, Rig/rig-harness |
| Contesto e skill | ICM Architect, Agent Skills, OpenViking, Letta, ContextFS, skill-validator, icm-runtime, deepagents |
| Procedure e ripresa | Agent Graph, Durare, Duroxide, Apalis, Cloacina, Acts, Autumn Harvest, DBOS Rust |
| Primitive cognitive | Rig, RMCP, LLGuidance, BAML |
| Calcolo incrementale | Salsa, DICE, Feldera/DBSP, altre soluzioni pertinenti |
| Persistenza e integrità | SQLx, Rusqlite, BLAKE3, primitive atomiche |
| Skill Factory | GEPA, gepars |
| Interfacce e test | Utoipa/Schemars, Swift OpenAPI Generator, GRDB/SQLiteData, Turmoil/MadSim/proptest, Stateright, test visuali |

Indirizzi principali: https://github.com/SamuelXing/durare ; https://github.com/0xPlaygrounds/rig ; https://github.com/modelcontextprotocol/rust-sdk ; https://github.com/guidance-ai/llguidance ; https://github.com/storytold/craft-libs ; https://github.com/storytold/wordcraft ; https://github.com/storytold/pdfcraft ; https://github.com/Epistates/gepars ; https://github.com/context4ai/agent-graph ; https://github.com/volcengine/OpenViking ; https://github.com/letta-ai/letta-code ; https://github.com/letta-ai/context-constitution ; https://github.com/gepa-ai/gepa ; https://github.com/spotta85/anyagent ; https://github.com/slopus/happy-agent ; https://github.com/getlatentic/agent-harness ; https://github.com/strelov1/roy ; https://github.com/milind-soni/OpenMausBot ; https://github.com/alexsergivan/kwant ; https://github.com/deepseek-ai/deepseek-harness ; https://github.com/openclaw/openclaw . Sono piste, non componenti già acquisiti.

Esame diretto dei manifesti Cargo già effettuato nella conversazione:

| Repository | Riscontro statico | SHA blob manifesto |
|---|---|---|
| Durare | 0.6.0, MIT OR Apache-2.0, MSRV 1.88, backend SQLite selezionabile senza PostgreSQL, conductor/admin/otel opt-in, lockfile upstream non committato | 9878b666ec4bacbb468dc5c8a8e276ac943449fb |
| Rig | MIT, workspace modulare, rig-core/rig-harness/plugin da esaminare | 080806da0c6bc2dbc2efc3e7da515398ee4a62d3 |
| RMCP | 3.13.0, Apache-2.0, MSRV 1.88 | 95147d20be66ce4c0c5b12953083cd8a31990996 |
| LLGuidance | parser Rust separabile da python_ext, MSRV 1.87, licenza crate da verificare | 881c29deafe91fe15c954b4ee47993f8db3b59ef |
| Craft-libs | workspace MIT OR Apache-2.0, MSRV 1.95 | 779d1b7acefb30390aa8a56a90a12fbaaa09b04c |
| WordCraft | workspace 0.21.0, MIT OR Apache-2.0, MSRV 1.95, Craft-libs pin `21804e1e7e523b7d17d6ad6b80d401eee3e14320` | 05a1883514e1ab691ee00d62416d2fbe755c2b0d |
| gepars | gepa 0.1.0, MIT, reqwest, upstream dichiarato nicholasjpaterno/gepa | 3ca1d11b8a796865e21a3c09b9213ea3bf258e1a |

Questi riscontri non equivalgono a compilazioni o licenze transitive verificate. Priorità concreta: Durare SQLite (`--no-default-features --features sqlite`) e alternative, Rig/rig-harness, RMCP, primitive ArtCraft/NoteCraft. LLGuidance è utile soprattutto per decoder locali compatibili, non imporlo sui provider chiusi. Agent Graph è un riferimento Node dichiarativo, non sostituisce un motore durevole Rust. OpenViking ha profili di licenza da verificare (AGPL nel nucleo secondo precedente ricognizione); nessuna incorporazione di copyleft senza specifica valutazione, non formulare automaticamente giudizi legali di incompatibilità.

Metodo di acquisizione: URL esatto, commit SHA (non blob), licenza SPDX e testi, dipendenze e licenze transitive, genealogia, manutenzione, esame di build.rs e proc macro prima di esecuzione, sandbox senza segreti, feature minime, lockfile dedicato se necessario, cargo check/test selettivi, test differenziali e prova d'integrazione in una sezione R33. Distinguere ACQUIRE, ADAPT/EXTRACT, DEVELOP, REJECT con motivazione. Misurare lavoro evitato e lavoro residuo, non popolarità. Non spacciarsi per riproducibili se si usa fallback unlocked. Non trasformare lo scouting in una raccolta indefinita di link.

## 13. Funzioni professionali e integrazioni

### Posta e PEC

MailCraft e primitive S/MIME, BER, XML, CMS, PST, SQLite sono candidati. Pipeline `r33-pec-ingest`: IMAP watcher, acquisizione originale, verifica S/MIME, lettura daticert.xml, correlazione messaggio/ricevute di accettazione e consegna, deduplica per hash, proiezione degli elementi pertinenti nel Frame, outbox governata. Conservare tutti i messaggi PEC; IA può classificare e proporre, cancellazioni con conferma, nessun invio indebito. La validazione crittografica da sola non equivale a una pipeline PEC completa. Mail ordinaria visibile, posta e documenti accessibili anche in caso di indisponibilità di Google. MailCraft è un client: per indipendenza dalla posta Google servono backup e capacità di ripristinare il servizio, non il solo client.

### PCT, firma, fatturazione, attività

eSAW-Legal/PCT con due licenze resta essenziale; integrazione con fascicoli, atti, eventi, ricevute, buste, senza costruire inutilmente un redattore PCT completo. Firma digitale locale/remota, CAdES/PAdES, certificati e marche temporali da qualificare; sottoscrizione riservata al titolare. Fatturazione elettronica FatturaPA/SdI, compensi, proforma, pagamenti, riconciliazione. Calendar e Tasks, scadenze con controllo umano. Usare API ufficiali ove disponibili; automazione macOS (Shortcuts, App Intents, AXUIElement, AppleScript/JXA) quando necessario, senza aggirare protezioni. Non anticipare integrazioni non bloccanti il kickstart.

### Ricerca giuridica

Simpliciter Business e MCP, Normattiva, EUR-Lex; candidati LawMCP (https://lawmcp.ai/), LexCraft-IT (https://github.com/LexCraft-IT/mcp-legal-it), Jurio (https://jurio.it/), Gestiolex Corpus (https://github.com/avvocati-e-mac/skill-legali/tree/main/Gestiolex%20Corpus), altri progetti normattiva-mcp, it-eli-mcp, Ansvar Gateway. Verificare copertura, licenze, condizioni, precisione e provenienza. Il Source Validator riscontra indipendentemente le fonti; ricerca deliberata di precedenti contrari, nessuna citazione inventata. AnonyMCP è candidato alla pseudonimizzazione, non banca dati.

### Comunicazioni e mobilità

WhatsApp come ingresso clienti (gateway da qualificare), centralino Zadarma con agente Elena, numero verde, trasferimenti ai due avvocati, riepiloghi e appuntamenti ove consentiti. Integrazioni Apple: Continuity Camera, scansione iPhone tramite VNDocumentCamera, OCR locale, QuickLook Preview Extensions, Handoff, Universal Clipboard, App Intents, Shortcuts, WidgetKit/Live Activities per scadenze con riservatezza. Voce/dettatura e trascrizione locale. Nessun tablet necessario; Android non prioritario nel regime Apple.

## 14. Interfaccia, hardware, cloud e separazione degli ambienti

Interfaccia nativa Apple Swift/SwiftUI, AppKit dove opportuno, HTML interattivo per viste strutturate. Scrivania Studio (pratiche, comunicazioni, agenda, attività), scrivania pratica (Frame, fonti, conversazioni, questioni), area cognitiva (modelli, specialisti, incarichi, confronto). Mostrare le complessità tecniche solo quando servono. L'avvocato deve avere risultati e decisioni da assumere, non amministrare i runtime. Non obbligare alla replica di tutte le applicazioni Google o Craft.

Hardware progettuale, subordinato a finanziamento/acquisto: Mac Studio M5 Max (configurazione considerata 18 CPU/40 GPU, 64 GB memoria unificata, SSD 512 GB); due MacBook Air M5 (10 CPU/10 GPU, 32 GB, SSD 1 TB, 13,6 pollici); due monitor Philips 439P1/00 42,5 pollici 4K; UPS Eaton 5P1150IG2; due iPhone. Non assumere disponibilità commerciale o acquisto già verificati. Il Mac Studio ospita servizi e calcolo locale, le postazioni Apple sono interfacce professionali. Nessun requisito di offline permanente prolungato; continuità degradata e copie indipendenti restano importanti. Nessun NAS aggiuntivo deliberato.

Sviluppo: GitHub, CI/GitHub Actions nei limiti disponibili, Codex Cloud, DOT Direttore CANTIERE, Drive documentazione. Solo dati sintetici o pubblici nel repository, che risulta pubblico. CHUWI è il Celeron J4100 con 8 GB RAM, distinto dal MiniPC N100; dopo discussione sulla chiavetta USB e recupero della macchina, il titolare ha deciso di lasciare lo sviluppo in cloud. CHUWI non deve essere reinstallato o configurato ora. Eventuali login personali su postazioni correnti, solo quando indispensabili. Sviluppo cloud e ambiente professionale definitivo sono due questioni distinte.

## 15. Account, abbonamenti, costi e privacy

Il titolare vuole separare l'ambiente di sviluppo dal lavoro professionale attualmente in corso; il costo della confusione fra ambienti supera qualche decina di euro di abbonamento. Gli account, abbonamenti, progetti e conversazioni attuali devono continuare invariati sino al collaudo del nuovo ambiente. Nessuna cancellazione automatica, nessuna migrazione di DOT o conversazioni senza verificarne continuità e portabilità. Non creare un altro account Google: utilizzare `avv.pignata@gmail.com` per sperimentazione personale e `studio@pcr.legal` per costituire l'organizzazione definitiva; in seguito identità individuali `carlo@pcr.legal` e `federica@pcr.legal`, da confermare, senza credenziali condivise. L'indirizzo istituzionale può diventare gruppo/casella condivisa secondo configurazione, previa conservazione dei contenuti. Non presumere che si possa cambiare email o trasferire la memoria di ciascun provider.

La preferenza è sperimentare con formule professionali quando corrispondono al regime definitivo, evitando inutili prove consumer non equivalenti; mantenere consumer quando ha utilità autonoma di sviluppo, es. Antigravity. Budget indicativo circa 60 euro/mese aggiuntivi, non tetto rigido; 60 euro sono diversi da 200 euro. Fasce proposte: fino a 60 ragionevole, 60–100 con utilità concreta, oltre 100 motivazione specifica. Nessun acquisto autonomo da parte degli agenti. Il titolare acquista personalmente dopo indicazione di costo, piano, ragione e passaggi minimi; non procrastinare senza motivo.

| Prodotto | Indicazione maturata (da verificare al checkout) |
|---|---|
| Workspace Business Starter | 8,10 EUR/mese flessibile, 1 licenza; ipotesi iniziale economica |
| Workspace Business Standard | 16,20 EUR/mese flessibile, 1 licenza; preferenza più recente per Notebook e Agent nelle app, se effettivamente abilitati |
| Workspace Business Plus | 25,30 EUR/mese flessibile per utente, due utenti 50,60; annuale 42,20 complessivi/mese; previsto negli allegati finanziati, da attivare al regime secondo vincoli |
| ChatGPT Business | proposta 1 licenza circa 25 USD/mese, dominio professionale, verificare eleggibilità e prezzo EUR/IVA |
| Google AI Pro | circa 22 EUR/mese, avv.pignata@gmail.com, se non già attivo, per Antigravity e sviluppo |
| Claude Team | proposta differita; due Standard circa 50 USD/mese secondo ricerca, verificare minimi, crediti e condizioni |
| Gemini Enterprise | differito finché utilità e quote non dimostrate |

Configurazione iniziale preferita nella ricerca: Standard + ChatGPT Business + Google AI Pro, circa 63 EUR/mese indicativi, senza altri acquisti. Non risulta accertato che le nuove sottoscrizioni siano state attivate. Le cifre sono stime e prezzi riportati in una ricerca precedente, non preventivi certi; verificare cambio, IVA, regione, sconti e rinnovi. Per Workspace verificare su https://admin.google.com/ se l'organizzazione esiste già; non duplicarla. La precedente ricerca indicava che non è normalmente possibile combinare Starter e Plus nella stessa organizzazione Business, salvo accordi specifici: partire con una sola licenza e cambiare edizione al regime, da verificare. Business Starter dispone già di condizioni professionali, Plus aggiunge controlli; nessuna edizione determina da sola la conformità GDPR. Non cambiare record MX: studio@pcr.legal è già operativo presso l'attuale fornitore e Cloudflare gestisce il dominio. Verifica dominio separata dalla migrazione della posta.

La ricerca ha segnalato che le normali Data Regions Workspace non si applicano automaticamente a Gemini Notebook; Notebook for business ha disciplina regionale separata e opzioni UE da verificare. Non attribuire a Workspace Plus garanzie di residenza, elaborazione o trasferimento per Notebook senza verifica specifica. Prima di trattare dati reali: CDPA/DPA, ruoli e subresponsabili, addestramento, conservazione, cancellazione, trasferimenti, residenza effettiva, accessi, sicurezza, GDPR, segreto professionale, Vault ove pertinente e condizioni specifiche di ciascun modello/esecutore. Le future funzioni annunciate non sono già disponibili. Usare esclusivamente materiali sintetici per prove CANTIERE. La ricerca ha inoltre riportato crediti Antigravity Enterprise Standard 10 USD e Plus 15 USD mensili per licenza, con quote settimanali e configurazione billing: non acquistare Enterprise soltanto per questi crediti senza verifica.

## 16. Continuità operativa e prova di uscita

Il criterio di successo non è la dismissione di Google. È poter continuare a lavorare quando Google non è più disponibile o conveniente. La resilienza comprende rischio di sospensione dell'intero account, non soltanto cessazione di un singolo servizio. Conservare dominio indipendente (Cloudflare), originali e copie ripristinabili fuori dall'account, posta, agenda e dati essenziali, elaborati in formati portabili, identificativi, fonti, skill, procedure e stato utile degli incarichi. Un backup deve essere indipendente dalla sincronizzazione e ripristinabile; una cancellazione può propagarsi via sync. Predisporre progressivamente anche accesso, identità e servizi alternativi, senza assumere che il dominio da solo garantisca continuità della posta.

| Indisponibilità simulata | Prova di continuità |
|---|---|
| Gemini | Proseguire con GPT, Claude o locale qualificato |
| Notebook | Recuperare originali, fonti, analisi e stato utile |
| Docs | Modificare documenti con WordCraft o strumento alternativo |
| Drive | Accedere a copie indipendenti e ripristinarle |
| Minis | Ricostituire specialisti dalle definizioni portabili |
| Workspace Studio | Eseguire procedure essenziali in altra infrastruttura |
| Gmail/account Google | Recuperare comunicazioni e predisporre servizio alternativo |
| Intero ecosistema Google | Aprire la pratica, ricostruire stato, consultare documenti, redigere e proseguire con strumenti alternativi |

Simulare su fixture, senza disattivare account reali. Definire livelli di continuità essenziale e degradata, tempo di ripresa, perdita massima tollerabile e lacune. Questi ultimi parametri non sono ancora deliberati: determinarli in base alle esigenze effettive. Non replicare tutte le funzioni avanzate per il solo fine della prova di uscita. Sostituire componenti quando vantaggio professionale, sicurezza, costo o continuità lo giustificano.

## 17. Vincoli economici e finanziamento

R33 non deve aumentare l'impegno di Matteini rispetto a R30, preferibilmente deve ridurlo. R30 resta riferimento amministrativo; R31 non vincolante. Deroghe agli allegati A/B e al preventivo richiedono preventiva autorizzazione Unioncamere e, ove necessario, accordo scritto del fornitore. Non modificare unilateralmente corrispettivo o oggetto finanziato. Il contributo del CANTIERE deve essere misurato in codice acquisito e qualificato, non conteggiato due volte rispetto allo sviluppo agentico già previsto. Il vantaggio economico può consistere in maggiore valore a parità di corrispettivo; non equivale a una riduzione automatica del prezzo pattuito. Nessuna spesa autonoma, nessuna modifica a main o merge non autorizzato.

Ricostruzione precedente del quadro B26 (non riaperto in questa stesura): hardware 8.044,16 EUR; sviluppo 18.060 (F1 5.790, F2 4.570, F3 3.640, F4 4.060); installazione 2.140; bugfix/assistenza 24 mesi 1.800; Workspace 1.210,80; Simpliciter 1.000; consulenza 2.000; formazione 500; totale 34.754,96 EUR al netto IVA. R30 precedente 35.593,75; hardware R30 7.947,75. Contributo teorico 70% 24.328,47 e quota Studio 10.426,49: non concessione accertata. Hardware B26: Mac Studio 3.311,87, MacBook 2.987,28, monitor 1.123,77, UPS 621,24. Workspace previsto due licenze Business Plus 24 mesi; Simpliciter Business con MCP secondo allegati. Preventivo Matteini 22.000, 18/10/2026, sviluppo/installazione/assistenza; milestone 30/20/20/30, condizionato alla concessione, codice di proprietà e assenza lock-in, da verificare sugli originali.

Precedente stima meramente estimativa del valore equivalente residuo sviluppo/installazione/assistenza: R30 22.000; ricomposizione prudenziale 17.680 (-19,6%); contributo CANTIERE contenuto 15.571 (-29,2%); significativo 13.462 (-38,8%); elevato 11.353 (-48,4%). Non sono risparmi misurati, ore collaudate o nuovi preventivi. Con Google-first la stima deve essere rielaborata quando siano note le funzioni effettivamente utilizzabili, il lavoro evitato, le integrazioni necessarie e i requisiti residui di resilienza. Non aumentare percentuali per sole scoperte documentali.

## 18. CANTIERE: mandato, stato e registri

Repository: https://github.com/avvpignata-git/R32-Cantiere . Issue #3 mandato permanente: https://github.com/avvpignata-git/R32-Cantiere/issues/3 . Issue #4 T17 discovery/harness: https://github.com/avvpignata-git/R32-Cantiere/issues/4 . Issue #1 qualificazione esecuzione cloud; PR #2 prova minima storicamente 3 test superati; PR #5 Frame sospesa; PR #6 lavoro G0 e specifica harness secondo ultimo rapporto. Branch presenti verificati il 12 dicembre: `r33/acquisition-registry`, `r33/frame-prototype`, `r33/t16-discovery`, `r33/t17-harness-discovery`. Non dedurre avanzamento dai soli branch.

Mandato #3 aggiornato e verificato durante la chat con direttive consolidate: (i) 12 dicembre, harness utilizzabile, acquisizioni, ICM e priorità; (ii) separazione abbonamenti e sviluppo; (iii) R33 a sostituibilità permanente, Google-first e prova di uscita; (iv) capacità cognitive locali complementari, subordinatamente al finanziamento e disponibilità del Mac Studio. Le ultime due integrazioni sono vigenti. La issue #4 contiene specifiche T17, G0, audit, ricognizione dei donatori. Il DOT è incaricato di leggere i mandati all'avvio. Non risulta accertato che abbia già letto le ultimissime direttive. Non è stata modificata direttamente l'identità o il prompt interno del DOT.

DOT: **R33 DIRETTORE CANTIERE**. Automazione esistente **Sviluppo Cantiere R33**, ID `Automation_fdf6b4c467248191a8276dfa3e1d5ee1`, cadenza oraria, già configurata per leggere #3/#4, lavorare G0 e acquisizioni in parallelo, registrare evidenze e continuare. Nella chat è stato tentato un aggiornamento delle istruzioni il 12 dicembre; la risposta di aggiornamento non è disponibile nella trascrizione, quindi il salvataggio va ricontrollato prima di dichiararlo riuscito. Non creare una seconda automazione concorrente. Ultimo rapporto effettivamente letto: esecuzione completata alle 04:08:50 UTC del 12 dicembre, S/MIME firma distaccata valida e alterazione rilevata, parser MIME conservazione byte anche non UTF-8. Sono risultati riferiti dal CANTIERE, non log verificati indipendentemente in questa stesura. Prossimo test riferito: collegare estrazione e verifica sulla stessa busta, rifiuto MIME senza delimitatore di chiusura. G0 aperto: sessione privata Antigravity/Codex non pronta, nessun prompt inviato nel ciclo.

Evidenze riportate: https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48923274191 ; https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48928997402 ; specifica PR #6 https://github.com/avvpignata-git/R32-Cantiere/blob/7b82405bd324f5498fe2886df5af6e4538b14ced/harness-g0/SPECIFICATION.md ; coda G0 https://github.com/avvpignata-git/R32-Cantiere/issues/4#issuecomment-7626130726 . Non dichiarare attuale stato delle PR o CI senza controllo live.

Metodo permanente: a ogni attivazione leggere issue, branch, PR, test, riprendere dal punto comprovato, realizzare e collaudare un segmento, depositare SHA/output, registrare prossimo passo e avviarlo se possibile. Se bloccato, continuare altro filone autorizzato. Il rapporto non conclude l'incarico. Segnalare quanto fatto e solo gli ostacoli che richiedono intervento del titolare, senza chiedere conferme ridondanti. Judge indipendente. Nessuna promessa di lavori non eseguiti. Dati sintetici/pubblici, no main, no merge, no spesa, rispetto finanziamento. Il CANTIERE non deve confondersi con il patrimonio professionale dello Studio.

### 18.1 Audit del prototipo Python T17

Il prototipo `demo_project_resume.py` e `test_project_resume.py` è banco di prova reversibile, non prodotto né prerequisito bloccante. Rev.1 riportata nell'audit #4: 8 pass, 1 fail (fonti contrarie non rilevate A/B, adapter ignora risorse iniziali); i risultati di quella prova sono stati riportati nell'issue, ma la ricostruzione corrente non dispone del log integrale. Rev.2 effettivamente eseguita nella precedente chat: 7 pass, 2 fail. Test_07 trace guard,draft,review,gate, mancato commit perché gate terminale anche quando approvato. Test_08 zombie completion accettata prima di nuovo lease perché token ancora valido e scadenza/stato/proprietario non verificati. Benchmark A 23598 token input stimati/0 letture/7 su 7 fonti contrarie; B 600/0/7; C 601/15/7; D 687/23/7. Sono stime sintetiche, non token dei provider; B omette materiali probatori, qualità equivalente non dimostrata. C riduce input stimato rispetto ad A di circa 97,5%, non misura il costo reale né la qualità.

Altre criticità: fork/join sequenziale, revisori non ricevono bozza, digest snapshot non fissa e verifica tutti i payload, risorse obbligatorie/forbidden e budget non sempre controllati, D perde prescrizioni, fonti fittizie marcate validated, filtro regex non dimostra resistenza semantica a prompt injection, metriche statiche, patch/commit/rifiuto in RAM, approval_event_id stringa non verificata, idempotency key non vincola payload. Patch successiva proposta: transizione gate approvato/rifiutato, thread pool, digest delle risorse e controllo lease, metriche non misurate dichiarate. Rimangono difetti: ai revisori passa lunghezza della bozza, non contenuto; completion ammette lease_expires_at=0 e now=0 default; non verifica owner/stato; digest non verificato alla lettura; ripetibilità non misurata. Non è stato acquisito un collaudo indipendente 9/9. Correggere chirurgicamente solo se utile, non trascorrere il tempo a riscrivere il simulatore. G0, acquisizione Rust e kickstart Google prioritari.

Benchmark da preservare se ripreso: sei incarichi sintetici differenziati (due fonti contrarie, due contraddizioni probatorie, due redazione/revisione con sopravvenienza); A/B/C/D; 16 metriche: input cumulativi, chiamate, rispetto prescrizioni, fonti contrarie/lacune, locator/fonti inventate, resistenza injection, cambio modello, output/reasoning osservabili, quota, latenza, qualità indipendente, interventi umani, recuperabilità crash, ripetibilità, manutenzione, recepimento Company Brain a codice invariato. Distinguere misure/stime/non osservabile. Test negativi: cross-case, forbidden, fonti fittizie, locator falso, stale base, conflitti, invalidazione selettiva, rifiuto senza retry, cambio modello, crash prima/dopo effetto remoto, esito ambiguo e fencing. Non dichiarare qualità semantica da adapter simulati.

### 18.2 Mappa dei mandati tecnici

T01 Frame; T02 Core Rust durevole; T03 ArtCraft documenti/posta/PEC; T04 agenti/harness; T05 catalogo azioni e MITL; T06 UX Apple/FigCraft; T07 banche dati; T08 PCT/eSAW; T09 firma; T10 fatturazione; T11 primitive ArtCraft trasversali; T12 automazione macOS; T13 continuità e mobilità; T14 Company Brain/Skill Factory; T15 hardware opportunistico; T16 discovery ArtCraft/REA; T17 discovery e ricomposizione harness, G0 e ICM. Il T16 iniziale prevedeva ricognizione genealogica, acquisizione moduli e commit, build isolate, test differenziali e evidenze. Non tutte le attività risultano realizzate. T17 deve ora servire al doppio filone Google-first e autonomia, non vincolare l'operatività al completamento della ricomposizione.

## 19. Sequenza operativa e criteri di successo

Non imporre fasi seriali. Le denominazioni R33.0–R33.6 e G1–G4 emerse nella conversazione sono proposte di organizzazione, non nuovi requisiti immutabili. Il concetto precedente di fase finale di dismissione Google è superato.

| Priorità | Risultato concreto |
|---|---|
| P0 | Verificare organizzazione Workspace pcr.legal esistente; predisporre attivazione Standard se appropriata, senza cambio MX |
| P0 | Verificare Gemini Agent/Notebook/Minis sul piano italiano, prima pratica sintetica funzionante |
| P0 parallela | G0 Antigravity e Codex, sessioni ufficiali, quote e addebiti |
| P0 parallela | Acquisizione concreta di adapter e harness donatori, non sola rassegna |
| P1 | Patrimonio metodologico portabile e specialisti iniziali, utilizzabili subito anche in Google |
| P1 | Compilazioni/test selettivi Rig, Durare SQLite, RMCP e ArtCraft/NoteCraft |
| P1 | Prima sezione harness multimodello con sessioni persistenti e secondo parere |
| P1 | API ufficiali Notebook, Agent, MCP/A2A/StreamAssist e limiti commerciali |
| P1 | Copie indipendenti e prima prova di uscita sintetica |
| P2 | Routing adattivo, procedure dichiarative, Skill Factory graduale |
| Differita | Implementazione autonoma Frame, integrazioni professionali complete |
| Condizionata | Mac Studio e benchmark locali dopo disponibilità hardware |

Misurare produttività professionale, tempo di redazione e ripresa della pratica, riduzione delle correzioni ripetitive, precisione delle citazioni, fonti contrarie individuate, passaggi manuali, costi e quote, manutenzione, interventi richiesti agli avvocati, capacità di sostituzione e continuità. Non misurare successo dalla quantità di codice, numero di agenti o percentuale di Google sostituita. Il primo ambiente utile può essere in gran parte Google; il sistema proprietario aggiunge progressivamente ciò che è migliore o indispensabile alla resilienza.

## 20. Fonti progettuali e documenti da mantenere

Dossier architetturale precedente v1.0 (non aggiornato in questa stesura): https://docs.google.com/document/d/11N8Bm8GaDsms3hi6ZvUFWWzjZ2Yzg9LmDZaGREPF4JQ/edit?usp=drivesdk . Cartella R33: https://drive.google.com/drive/folders/1qM6_w-g6mlhYzw9O1kACBHPTICkKhaAQ . Consultazione II: https://docs.google.com/document/d/1HJA3SjUSfg4-7JkGV8BNfeB9jOmjO4NQ6XbdOlouqgc/edit . Consolidamento v0.2: https://docs.google.com/document/d/1iLA5RwJ3V3y8f9Tfn7WmEZocwC7EN7wAuhfbcxONkc/edit (identificativo da verificare prima dell'uso; non assumere valido un URL ricostruito). I documenti e gli allegati amministrativi originari non sono stati riaperti in questa stesura. Conservare il dossier precedente, non sovrascriverlo con una sintesi non approvata. Questo documento è un nuovo handoff autonomo; le direttive live GitHub possono contenere avanzamenti successivi.

## 21. Questioni aperte da non trasformare in fatti

- Funzioni Google effettivamente abilitate in Italia, piano e condizioni contrattuali; disponibilità reale dei Minis, API cognitive Notebook e invocazione esterna; differenza fra prodotti consumer, Workspace e Enterprise.
- G0 reale: login, piano, quote, streaming, cancel, ripresa, assenza di extra costi e condizioni applicabili. Non ancora qualificato integralmente.
- Stato effettivo delle PR/CI, specifica integrale consolidata, donatori compilati, test Python successivi e ultimo run del DOT: verificare live.
- Avvenuto salvataggio delle istruzioni dell'automazione più recenti: ricontrollare; mandato GitHub #3 aggiornato e verificato, ma ricezione da parte del DOT non provata.
- Esatto rapporto JSON/SQLite e specifica integrale dei sette livelli contestuali originari.
- Prestazioni e qualità dei modelli locali, disponibilità hardware e finanziamento; modalità d'integrazione con Google.
- Protezione dei dati professionali per ciascun servizio, residenza, trasferimenti, contratti, backup, recupero, RTO/RPO e regime di posta alternativo.
- Costi italiani effettivi, abbonamenti realmente attivati e impegno residuo Matteini; non presumere risparmi o concessione.

## 22. Indicazione conclusiva per la prossima chat

Riprendere da qui, non tornare alla concezione superata di un harness necessariamente autonomo prima dell'operatività. Google-first, autonomia come capacità permanente, sostituzione selettiva, modelli locali integrativi, patrimonio portabile, prova di uscita, costi controllati. Mantenere i due filoni concorrenti. Prima di chiedere al titolare di intervenire, verificare se il CANTIERE può completare autonomamente il lavoro. Quando serve il titolare, indicare un'azione concreta, breve, con costo e ragione. Non chiedere di ripetere decisioni già assunte. Aggiornare questo documento con le decisioni successive senza cancellare arbitrariamente i dettagli utili; mantenere data, versione, stato delle verifiche e riferimenti alle evidenze.

# 23. Integrazione vigente: qualità professionale, Legal Performance Lab e specializzazione giuridica

Aggiornamento del 12 dicembre 2026, successivo alla redazione del Context Master v2.0. Le sezioni precedenti sono integralmente conservate. Questa integrazione prevale sulle precedenti formulazioni eventualmente incompatibili. Il titolare ha approvato il principio di qualità professionale inderogabile e ha richiesto l'aggiornamento dei documenti e dei mandati. I nuovi filoni T18–T20 sono stati inseriti nel mandato permanente GitHub #3 con verifica di uguaglianza del testo restituito dal servizio: https://github.com/avvpignata-git/R32-Cantiere/issues/3 . Non ne consegue che il DOT abbia già letto o eseguito i mandati.

## 23.1. Principio sovraordinato

La qualità professionale è sempre al primissimo posto, inderogabile. Correttezza giuridica, esistenza e pertinenza delle fonti, completezza, profondità, precisione, fedeltà alle istruzioni e integrità documentale sono requisiti di ammissibilità. Riservatezza, affidabilità e continuità non possono essere sacrificate. Velocità, costi, consumi e quote devono essere ottimizzati soltanto fra configurazioni professionalmente idonee. Il risparmio non compensa un errore critico. Non degradare silenziosamente la qualità in caso di esaurimento delle quote; segnalare l'insufficienza e ricorrere a esecutore qualificato o all'avvocato, senza spesa autonoma. Applicare il principio a Google-first, esecutori locali, acquisizioni, skill, router e sperimentazioni. Non imporre riscritture né accorciamenti dei testi approvati. Nessuna promozione di modifiche sperimentali sulla sola base del punteggio aggregato.

## 23.2. Legal Performance Lab

Laboratorio permanente di valutazione e miglioramento, non ulteriore applicazione quotidiana per gli avvocati. Cinque responsabilità logiche: Benchmark Registry, Evaluation Engine, Model Qualification, Skill Evolution, Harness Evolution. Il laboratorio può essere Python, riutilizzando runner esistenti; non riscrivere tutto in Rust. Il prodotto mantiene le proprie primitive Rust quando utili. Il laboratorio non è prerequisito bloccante del kickstart Google. Misurare la configurazione completa modello + harness + skill + strumenti + contesto + impostazioni, non il modello isolato. Distinguere risultati pubblicati da terzi, prove direttamente riprodotte, stime e valori non osservabili.

Benchmark Registry: conservare modello/versione, provider, benchmark/versione, harness, skill, strumenti, giurisdizione, tipo di incarico, campione, metodo e modello giudice, data, metriche originarie, costo, quota, latenza, fonte e limiti. Non aggregare indiscriminatamente classifiche eterogenee. Capability Router: prima escludere configurazioni inadeguate per qualità, riservatezza e affidabilità; fra le rimanenti privilegiare quella migliore per il compito e ottimizzare risorse senza degradare standard. Possibili esecutori: Gemini Notebook, Gemini Agent, Minis, GPT, Claude, harness esterni, modelli locali qualificati e primitive deterministiche. Non presumere API o quote disponibili. Qualificare ogni ruolo permanente e Case Director mediante prove funzionali distinte dalla mera materia giuridica: pianificazione, estrazione, analisi probatoria, ricerca, strategia, redazione, revisione, confutazione, fonte, stile, impaginazione, consegna e continuità.

## 23.3. T18 – Legal Evaluation: fonti e acquisizioni

- Harvey LAB https://github.com/harveyai/harvey-labs : oltre 1.200 attività, 24 aree, oltre 75.000 criteri dichiarati; runner, grader, rubriche, libreria Python lab-core (release 1.4.0 riportata). Acquisire separatamente codice e dataset, verificare licenze e condizioni dei materiali.
- Artificial Analysis LAB-AA v1.1 https://artificialanalysis.ai/evaluations/harvey-lab-aa : 120 incarichi riservati, 24 aree, controllo delle allucinazioni materiali; Stirrup https://github.com/ArtificialAnalysis/Stirrup come harness sperimentale Python con tool, skill, subagenti, sandbox.
- Vals https://www.vals.ai/benchmarks/hlab-v1 : metodologia distinta; Mercor https://www.mercor.com/apex/partner-benchmarks/harvey-lab-leaderboard/ : 1.749 incarichi dichiarati, tre esecuzioni. Non confrontare percentuali senza identità di protocollo.
- LegalBench: 162 attività, sei dimensioni (issue spotting, rule recall, application, conclusion, interpretation, rhetorical understanding), 40 autori dichiarati. Vals Legal Research Bench: 413 quesiti, 5 pubblici, 200 in licenza, 208 riservati; non acquistare il dataset in questa fase.
- JuriFindIT https://aclanthology.org/2026.findings-eacl.221/ : 895 quesiti esperti, 169.301 generati, oltre 23.000 articoli collegati, diritto civile, penale, AML e privacy. Distinguere quesiti esperti e generati. JustifIT-QA https://aclanthology.org/2026.emnlp-main.593/ : risposte giuridiche italiane e passaggi normativi di supporto, critica e revisione.
- Caucus https://github.com/gral-digital/caucus ; OpenLegalBenchmark https://github.com/LegalAIgroup/OpenLegalBenchmark ; EU Legal Data Curation https://github.com/MercorEUplatform/EU-Legal-Data-Curation ; Awesome Legal Benchmarks https://github.com/narcolepticchicken/awesome-legal-benchmarks ; italian-legal-llm-panel nel repertorio https://github.com/avvocati-e-mac/skill-legali . Candidati da qualificare, non acquisizioni completate.
- EuLLM legal-it-8b https://huggingface.co/EuLLM/legal-it-8b : candidato locale alimentato da fonti normative verificate, non ricercatore autonomo; scheda segnala allucinazioni senza contesto e copertura giurisprudenziale non generale. Mac Studio condizionato al finanziamento.

Tutti i numeri precedenti derivano dalla ricognizione documentale della conversazione, non da riproduzione indipendente. Verificare versioni, fonti originarie, licenze, commit e classifiche live prima dell'uso. Non sostenere costi di benchmark senza autorizzazione. Usare campioni sintetici e fonti pubbliche nel CANTIERE.

## 23.4. T19 – Harness Evolution: paper, risultati e primitive

Meta-Harness https://github.com/stanford-iris-lab/meta-harness ; paper https://arxiv.org/abs/2603.28052 (Lee, Nair, Zhang, Lee, Khattab, Finn; 30 marzo 2026). Ottimizzatore a modello fisso accede a codice, configurazioni, risultati e tracce osservabili delle sperimentazioni per proporre modifiche eseguibili. Miglioramenti dichiarati: classificazione +7,7 punti con un quarto dei token contestuali rispetto a riferimento; retrieval matematico +4,7 punti medi su cinque modelli non utilizzati per ottimizzazione; miglioramenti TerminalBench-2. Non generalizzare i valori. File ONBOARDING.md letto direttamente, blob 383b0d109bac333146d94c52e1aed8bbe4166383: specifica del dominio, baseline, interfacce, budget, stop rule, separazione del test finale, accesso alle tracce, artefatti associati alle configurazioni.

Joel Niklaus https://github.com/JoelNiklaus/harness-optimization , directory legal_agent_bench. File HARNESSES.md blob ce8cff1e07edd58ff4bbdb3ead5711b9345b0e99 e notes.md blob 58cdf70ffa421b3389cb0a2e3a91aca44815a083 letti direttamente. Sono identificativi di blob, non commit. DeepSeek V4 Pro: sviluppo 24 task, tre trial per candidato, 22 iterazioni riferite, pooled 63,1→83,3%, all-pass 0→4,2%; test separato 100 task, una esecuzione per task, Sonnet 4.6 judge, rerun guasti transitori provider: pooled 63,4→80,1%, macro 65,0→80,2%, all-pass 0→5%. Token medi test 1,76M→2,19M, incremento circa 24%. Non confondere pooled con percentuale di incarichi integralmente superati. Risultati degli autori, non riprodotti. Confronti stesso test: Pi 45,4%, Goose 23,2%, mini-swe-agent 3,5%; differenze di timeout e consegna, token mancanti per alcuni baseline. Non graduatoria generale degli harness.

Lineage: analysis_coverage_playbook, drafting_matter_repair, deliverable_landing_gate, deliverable_finish_guard, matter_fidelity_finish_guard, markup_loop_guard, matter_audit_allwork. Toolcall_json_repair promosso manualmente e incorporato. Altri candidati: multi_deliverable_landing_gate, deliverable_superset_gate, deliverable_reassembly_gate, matter_audit_quorum, markup_review_playbook, matter_fidelity_loop_breaker, matter_fidelity_review, landing_gate_loop_breaker, loop_circuit_breaker, delivery_assurance_gate, drafting_matter_playbook, self_review_revise, output_completion_gate, issue_spotting_playbook. Non tutti migliorano; preservare risultati negativi, rivalutare interazioni fra meccanismi. Five of top six code gates/audits, non solo prompting, secondo autori. Deliverable gate sfrutta il contratto LAB di file al top level output con nome esatto: per R33 adattare al vero contratto di consegna senza ottimizzare solo il punteggio.

Transfer della configurazione intermedia deliverable_landing_gate, non della finale: V4 Pro 63,4→76,9 (+13,5 pp); V4 Flash 64,6→79,0 (+14,4); Nemotron-3 Ultra 550B 63,8→64,2 (+0,4). Note riportano riduzione crash Nemotron ~10→~1 grazie al repair, ma peggioramento prompt sui task completati. Robustezza più trasferibile delle istruzioni cognitive. Quattro livelli: universale, metodo PCR, famiglia modello, incarico. Evitare generalizzazioni da tre modelli.

Errore sperimentale documentato: incumbent con coefficiente costo lambda .02 confrontato con candidato .01, promozione erronea di deliverable_finish_guard nonostante metriche peggiori. Ricalcolare entrambi con identiche condizioni e formula, conservare metriche grezze. Formula autori pooled + .5*all_pass - .005*tokens/1M è esempio sperimentale, NON criterio di qualità R33; gli errori critici non sono compensabili.

Acquisizioni prioritarie: (1) Deliverable Landing/Finish Gate deterministico, verifica esistenza, formato, integrità, accessibilità e identità dell'elaborato, per Docs, Craft, PDF, MD; mai dichiarare consegnato ciò che non esiste; (2) Matter Fidelity Audit per pratica, parti, oggetto, incarico e documenti distrattori; distinto da Matter Coverage Audit che verifica risorse richieste effettivamente consultate e lacune, senza obbligo indiscriminato di leggere tutto; (3) Tool Call Repair solo sintassi inequivocabile, nessuna invenzione di parametri sostanziali, nessun invio o mutazione ambigua; (4) loop breaker e timeout; (5) playbook di analisi, redazione, revisione e markup; (6) regressioni e ottimizzazione progressiva.

RRSI https://github.com/google-research/rrsi ; https://arxiv.org/abs/2609.24972 ; https://regularized-rsi.com/ : regolarizzazione del miglioramento ricorsivo, generalizzazione e contenimento di ottimizzazioni spurie; risultato Harvey LAB riportato 86,9→89,2 con Opus 4.8, condizioni diverse da Niklaus. GEPA https://github.com/gepa-ai/gepa e Rust gepars già individuati per evoluzione skill. Derivazioni da ispezionare: https://github.com/SuperagenticAI/metaharness ; https://github.com/001TMF/harness-forge ; https://github.com/ManagementMO/Meta-Harness ; https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact ; https://github.com/brenonaraujo/git-meta-harness ; https://github.com/google-research/harness2 ; Islo, Mixture of Self-Improving Branches, TTHE, RHO, RRSI e https://github.com/Tencent/VideoHarness-RSI . Censimento fork e licenze non esaustivo.

Ciclo: baseline immutabile, errori e tracce osservabili, proposta circoscritta, esecuzione isolata, valutazione comparativa, regressioni, verifica indipendente, qualificazione e introduzione controllata. Separare development/validation/holdout per pratica, sottrarre holdout e risultati finali all'ottimizzatore, non permettere modifica dei criteri o valutatore, evitare leakage e benchmark gaming, conservare fonti contrarie e varianti fattuali. Nessuna automodifica del sistema mentre lavora a pratica reale; nessuna promozione automatica in produzione. Non introdurre storico generalizzato delle decisioni degli avvocati: conservare evidenze sperimentali pertinenti e stato operativo. Nessuna richiesta di ragionamenti privati. GEPA per istruzioni, Meta-Harness per codice e procedure, RRSI per controllo delle modifiche, comune laboratorio; niente tre nuovi sistemi ridondanti.

## 23.5. T20 – Legal Intelligence Acquisition

LegalQuants Plugin OSS https://github.com/LegalQuants/lq-plugin-oss : tre prodotti Litigation, Transactional, Companion, 31 skill sorgente dichiarate in quattro gruppi, distribuzioni per ChatGPT/Codex/Claude. Comuni: legaldesign, lq-start, regulatory, timenarratives, wiki. Contenzioso: cite-check, client-update, correspondence, depositions, docreview, document-discovery, new-matter, organize-case-docs, pressuretest, writing. Transactional: closing-bible, closing-checklist, conform, definition-check, diligence, playbook-builder, playbook-review, read-redline, sigpack. Companion sette skill per apprendimento e metodo. Adattare le tecniche, non importare istituti processuali stranieri come discovery e depositions. Priorità analisi prova, confutazione, ricerca, revisione, controllo fonti e redlining.

LegalQuants Skills https://github.com/LegalQuants/lq-skills : comunità oltre 17 giurisdizioni dichiarate; Apache-2.0 generale salvo eccezioni. Candidati statutory-analysis, text-provenance, redlines, office-word-diff, superdoc-redlines, sgcite, bart-statutory-reference-checker, nda-review, legal-translation, skill-creator, license-comply. Verificare singoli SKILL.md, allegati, prompt, licenze e compatibilità.

LegalQuants AI https://github.com/LegalQuants/lq-ai : ambiente articolato, Apache-2.0 dichiarata; conversazioni ricercabili, matter projects, skill library, organization profile, skill creator, citation engine, knowledge bases, playbook executor, anonymization, gateway multimodello, autonomous layer, content source registry, citation ledger. Valutare singoli componenti, baseline o uso diretto, non adottare intera architettura automaticamente. EUR-Lex recupero CELEX documentato, ricerca libera non accertata; altri connettori CourtListener, GovInfo, SEC EDGAR. Dipendenze PyMuPDF AGPL/commerciale da qualificare; non inferire liceità da licenza del progetto principale.

Verifica diretta api/app/citation/verification.py blob ba678efae74e4b0ab797c7a430518b14c8ff09c5: (1) exact match su sottostringa Python del normalized_content agli offset, non byte dell'originale; (2) fuzzy RapidFuzz 95 su normalizzazione spazi/virgolette e OCR dove applicabile; (3) giudice LLM yes/partial/no, contesto +/-200 caratteri, partial può avere verified=True, confidence non probabilità calibrata; (4) ensemble sostituisce terzo stadio ove attivo, aggregazione strict/majority, fallback per budget. Judge disattiva anonimizzazione, rischi per riservatezza. Non usare fuzzy come citazione verbatim, negazioni e cifre possono cambiare significato; partial non passa gate obbligatorio. Unire locator/hash/originale ArtCraft, attribuzione, pertinenza, vigenza, giurisdizione e portata. Esiti separati verbatim, normalizzato, approssimato, parafrasi fondata, supporto parziale, non verificato; esistenza e pertinenza della fonte sono dimensioni autonome. Test negativi di negazioni, cifre, attribuzione, omissione, OCR e parafrasi. Non inviare materiali riservati a judge non qualificati. Anonimizzazione non empiricamente qualificata su corpus rappresentativo secondo documentazione esaminata.

Altri repertori: https://github.com/l0cka/legal-skills (98 skill, 15 aree, diritto australiano; Evidence Workflows 4, Cognitive Sparring 12, Workflow Router 1, MIT dichiarata); https://github.com/anthropics/claude-for-legal ; https://github.com/CMG-JA/codex-for-legal ; https://github.com/ThomasMoreAI/legal-skills-open (oltre 3.500 skill, 39 giurisdizioni dichiarate); https://github.com/rohasnagpal/legal-ai-skills (17 specialisti, 226 skill, 20 procedure dichiarate); https://github.com/lawyer-ai-org/legal-ai-skills ; https://github.com/ICTRecht/Legal-GenAI-Resources ; https://github.com/degenbmp-25/legal-workflows-plugin (32 procedure dichiarate); https://github.com/legalcode-md/legalcode-plugin ; https://github.com/judicialmind/legal-skills ; https://github.com/avvocati-e-mac/skill-legali (memo italiani, GestioLex, fonti, panel comparativo). Nove plugin comunitari OpenAI for Law, 47 skill dichiarate, LegalQuants, LECG, Skills.law: ricostruire mappa puntuale, non sommare risorse sovrapposte. Priorità repertori italiani, verifica fonti, analisi probatoria, strategia, preservazione del testo. Nessuna importazione massiva indiscriminata.

Licenze preliminari dichiarate: Harvey LAB, Meta-Harness, Stirrup, l0cka Legal Skills, Harness Forge MIT; LQ AI, LQ Skills (eccezioni possibili), ThomasMoreAI Apache-2.0. Verificare licenze individuali, dataset, dipendenze, attribuzione, fork e commit; non dedurre licenza di Niklaus da upstream. Le fonti documentali e i file esaminati non equivalgono a collaudi. Matrice donatore/file/commit/licenza/test/residuo. Acquisire direttamente runner Python, codice riutilizzabile, algoritmi, prompt, checklist, connettori, rubriche e procedure; adattare al diritto italiano e al metodo PCR. Misurare il lavoro ex novo eliminato, non inventare risparmi Matteini. Skill Factory: acquisizione e attribuzione, adattamento, prova comparativa, ottimizzazione, giudizio indipendente, skill portabile qualificata per Google/GPT/Claude/locale.

## 23.6. PCR-LAB: prime prove specifiche italiane

Proposta iniziale di circa 30 fixture curate, 20 famiglie: PCR-01 issue spotting; 02 normativa vigente; 03 applicabilità temporale; 04 ricerca giurisprudenza; 05 citazioni letterali; 06 autorità contrarie; 07 cronologia; 08 contraddizioni; 09 fatti/allegazioni/inferenze; 10 alternative processuali; 11 redazione atto; 12 domande e conclusioni; 13 tenuta difensiva; 14 migliore tesi avversaria; 15 stile senza perdita; 16 impaginazione PCR; 17 allegati/produzioni; 18 sopravvenienze; 19 scadenze candidate; 20 coordinamento multidisciplinare. Non assumere 30 fixture già realizzate. Esempio fondamentale: correggere esclusivamente errore indicato, preservare testo approvato, ripetizioni intenzionali, conclusioni e formattazione, verificare citazioni, consegnare file effettivo. Controlli deterministici di diff/struttura/DOCX/locator e giudizi semantici indipendenti. Errori giuridici materiali, fonte inventata, alterazione testo approvato, mancata consegna sono fallimenti non compensabili. Quattro dimensioni: qualità giuridica, fedeltà, robustezza, efficienza. Usare soltanto dati sintetici o pubblici nel CANTIERE.

## 23.7. Ordine operativo e stato effettivo

Mandati T18 Legal Evaluation, T19 Harness Evolution e T20 Legal Intelligence Acquisition aggiunti al mandato #3 e verificati. Primi risultati richiesti: T18 runner riproducibile con fixture e artefatto reale; T19 test offline deliverable gate e repair, poi confronto a modello fisso se autorizzato; T20 test citation engine negativi e prime skill PCR. Priorità di acquisizione: deliverable gate, matter fidelity, citation deterministico, manifesto fonti, repair, revisione critica, analisi probatoria, preservazione testo, runner Harvey, fixture PCR, registro capacità, ciclo evoluzione. Continuare kickstart Google, G0, Rust, sviluppo cloud; Frame autonomo differito, patrimonio metodologico portabile subito. Non attendere Mac Studio o laboratorio per iniziare ambiente Google. Qualità inderogabile. Nessuna spesa autonoma, no main/merge, dati sintetici/pubblici, vincoli finanziamento e nessun aumento impegno Matteini rispetto a R30. Nessuna prova a pagamento o installazione effettuata durante questa ricognizione; nessuna graduatoria aggiornata per singolo modello riprodotta, nessun censimento esaustivo dei fork o delle skill completato. Verificare live stato CANTIERE, non presumere ricezione del DOT. Il precedente dossier non è ancora integralmente confrontato e non va cancellato prima del consolidamento. La cartella Drive identificata nel precedente master come R33 risulta, alla verifica del 12 dicembre, denominata R32: identificare la destinazione effettiva prima del caricamento.


# 24. Aggiornamento del 13 dicembre 2026: architettura ibrida e acquisizioni successive

Questa integrazione conserva integralmente il testo precedente, che costituisce la ricostruzione storica. Per le ipotesi architetturali in evoluzione leggere prioritariamente questa sezione e R33_ARCHITECTURE.md; nessuna delle configurazioni candidate è già approvata come architettura definitiva. R33_CURRENT_STATE.md distingue risultati osservati, dichiarazioni di terzi e prove pendenti.

## 24.1 Indirizzo economico e architetturale

Le sette responsabilità logiche (Agent, Task, Context, Memory, Workspace, Model Router, Policy) non implicano sette motori proprietari. Un solo coordinatore operativo deterministico, planner cognitivo su richiesta, Case Director professionale temporaneo, organico permanente indipendente dal modello; nessun Act Director separato. Antigravity è primo candidato operativo, non vincolo architetturale. Principio: quality-first, deterministic coordination, hybrid cognition, subscription-aware, runtime-agnostic. Confrontare Antigravity SDK dominante, Strands AI Functions dominante, kernel derivato da Orkestra e LangGraph con deleghe. Non sovrapporre tutti gli orchestratori.

Abbonamenti qualificati preferiti per lavoro professionale ad alto consumo; API ammesse per orchestrazione e dove convenienti, locale ove qualificato, codice deterministico per attività non cognitive. Ordine di grandezza infrastrutturale 10–20 EUR/USD mensili accettabile, 100 EUR da valutare, non tetti né autorizzazione di spesa. La simulazione di 2500 interventi, 6,7M input e 1,28M output è ipotetica e da ricalcolare sulle singole righe e sulla fatturazione effettiva; non duplicare lettura dei fascicoli nel coordinatore. Qualità inderogabile e no downgrade silenzioso per quote. DPA per specifico servizio, non per marchio; ZDR e residenza UE non preclusioni assolute, pseudonimizzazione non anonimizzazione. Gateway Enterprise a consumo, non quota abbonamento; SDK cloud API/Cloud, non OAuth personale; CLI/ACP ufficiali per deleghe conformi, mai proxy inferenziale o riuso improprio OAuth. Workspace Standard e Expanded Access distinti da AI Pro/Ultra personali. Test sintetici/pubblici, dati professionali solo dopo qualificazione. Nessuna spesa senza autorizzazione. Impegno Matteini non superiore a R30, preferibilmente inferiore, salvi vincoli amministrativi e contrattuali.

## 24.2 Runtime e coordinamento: evidenze

Antigravity SDK: https://github.com/google-antigravity/antigravity-sdk-python ; types.py blob 64d9204e6a7879d7bbe4fca8a84c734d1f494b83 esaminato: SubagentConfig, InlineSkill, ereditarietà/override skill, CapabilitiesConfig, CompactionConfig, BudgetConfig, UsageMetadata, Step, WorkflowProgress, ToolCall/Result, HookResult, SessionContinuationMode. LocalOpenAIAgentConfig e LiteRTAgentConfig documentati; test parità cloud/locale, endpoint dei subagent, schema, strumenti, concorrenza. SDK aperto Apache 2.0, runtime proprietario. ACP sessioni non automaticamente interscambiabili con desktop/IDE. Fonti https://antigravity.google/docs/sdk/ ; https://antigravity.google/terms ; https://antigravity.google/docs/dynamic-workflows/ ; https://antigravity.google/docs/sdk/local-models/ ; https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools/connect-enterprise-gateway . Goal/Swarm/Teamwork/Learn/hooks/MCP Apps candidati, non equivalenza durevole dimostrata.

Hybrid Orchestrator https://github.com/google-gemma/cookbook/tree/main/apps/antigravity-hybrid-orchestrator ; hybrid_orchestrator.py blob cc60c28c0335ea50c7bdeed857dfa8dbcb370dc3: extract_public_skeleton, plan_with_gemini, Swarm.build/critique/test/run_lane. Planner riceve scheletro AST, worker locali, due candidati, confronto cieco, verifica e rollback. Lock serializza turni, stessa istanza locale, clear_history, JSON regex, fallback arbitrario prima alternativa se verdetto malformato, token stimati; checkpoint.py blob 2f47d2bec9a62ee05ee0a0b4a930284b9c3c0ccf riguarda pesi modello non incarichi. 97,2% token locali dichiarati in demo informatica, non trasferibili. Correggere fallimenti, completezza piano, risultati tipizzati e indipendenza revisori; non adottare demo come kernel durevole.

Strands AI Functions https://github.com/strands-labs/ai-functions ; pyproject blob b1dc6060eb48357858d98fc4ed4d755225aec758 Apache 2.0, Alpha, Python >=3.12; docs/architecture.md blob 4b7485cf039331cbd4e6ee75692aebcf09d10c9c: Spawnable, Thread, AIThread, Coordinator, Worker, ThreadHandle, Event, ThreadContext, post-condizioni, peer discovery, list_threads/send_message MCP; wrapper Claude Code, Codex, Kiro dichiarati. InMemoryCoordinator non dimostra durata a riavvio; log eventi ricostruisce storia, valutare minimizzazione e persistenza. Antigravity adapter da provare, non nativo accertato. Strands Harness SDK https://github.com/strands-agents/harness-sdk Rust developer preview; confronto con SDK Google, non duplicare loop. AWS Quick https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/ : coordinatore deterministico, thread, eventi e worker indipendenti, non presupporre codice prodotto disponibile.

Orkestra https://github.com/andyyaro/orkestra ; pyproject blob 8c0b4658a79ffa17d7047273211793f375d38c09 v0.5.5 Beta Apache 2.0 Python >=3.12, Pydantic/Typer/Rich/Tomlkit, test live opzionali; director/kernel, SQLite, adapter CLI, rate limits, revisione e idempotenza dichiarati; kernel non ancora letto (percorsi 404), separare worktree e logica coding. Distinto https://github.com/burakdemir16/Orkestra-CLI : fallback, quota, steering, stato; da ispezionare. LangGraph https://github.com/langchain-ai/langgraph : grafi, checkpoint, interrupt, ripresa; verificare semantica effetti esterni. Altri candidati ADK, OpenAI Agents SDK, Microsoft Agent Framework, CrewAI, Strands SDK, OpenCode, Pi, Basis, Octos; scegliere solo primitive distintive.

PyModel https://github.com/PyModel/antigravity-mcp ; package.json blob d0b2e8e1a8c7a2ffe8ed679b933156ec425c1c0f v2.11.0 MIT Node>=20 MCP/Zod; src/index.ts blob a5f3d69ff87652b7adbb17c924acf3d0e47b04eb stdio, chiusura pipe arresta figli gestiti. Test agy-contract dichiarato; CLI autenticata ufficiale, agy>=1.5.22 raccomandato per quote. Provare resume, cancel, disconnessione, quota, exact model, nessun fallback non qualificato. ACP per sessione interattiva; MCP per delega circoscritta; CLI headless per task tipizzato; SDK per workflow. AGY MCP https://github.com/sandraschi/agy-mcp gestione skill/config/lockfile, da ispezionare. ACP wrapper jiridanek/agy-acp, shubzkothekar/antigravity-acp, sibbl/google-antigravity-acp, openclaw/acpx, pingdotgg/t3code candidati.

## 24.3 Organico locale e portabilità

Gembassy https://github.com/google-gemma/gembassy ; README blob a1043ca706f63441c49bb7182261d06d422ac123 verificato: Apache 2.0, Python>=3.11 nessuna dipendenza obbligatoria dichiarata, cinque ruoli su un Gemma 4 E4B caricato una volta, prompt/dati specifici e chat condivisa, PASS, turni sequenziali max60 token temperatura 0, azioni hardware deterministiche e read-back, gran parte sensori simulati, function calling nativo assente. Demo M5 Pro LiteRT 3,5–3,9 GB circa 1 s/risposta dichiarati, non benchmark legale. Skill drafting Gemini da manuale con approvazione, eseguito solo prompt locale, non Python generato. Backend LiteRT, MLX, Ollama, llama.cpp, LM Studio, vLLM, Transformers dichiarati. Priorità P0 estrazione adattatori, identità/modello condiviso, partecipazione selettiva e skill drafting; non adottare chat comune indiscriminata né sostituire revisioni obbligatorie con PASS. https://gemma.ai/deployment/hybrid-routing/ . Mac Studio 64 GB: confrontare LiteRT-LM, MLX/oMLX e llama.cpp, Gemma/Qwen/GLM/DeepSeek/GPT-OSS/Mistral/Nemotron secondo PCR-LAB italiano; no preclusione a compiti complessi; misurare prefill, KV cache, quantizzazione, thinking/template, concorrenza, latenza e qualità. Nessuna prova hardware eseguita.

Maestro https://github.com/josstei/maestro-orchestrate ; README blob 462b7ffd02bfb4f09507383fec24e2c7f7506ef6 v1.6.4 Apache 2.0; scripts/generate.js blob 99a53b6bd20e5bd20078693638fc77c22b1d862f : manifest-expander, file-writer, stale-pruner, payload-builder, registry-scanner, entry-point-expander, runtime-config-map, metadata; dry-run/diff/clean. Genera da src canonico Antigravity/Claude/Codex/Qwen. P0 Brain Compiler, non importare 39 ruoli informatici; SDK adapter da realizzare/provare; pruner solo file generati. Oh My Antigravity https://github.com/HengWeiBin/oh-my-antigravity : hook e continuità, hyperplan/ulw-plan/ulw-loop/pi-goal, verificare reale disponibilità; altri r3dlex/oh-my-antigravity, first-fluke/oh-my-ag, d-s-Choi/oh-my-ag, tern/agy-orchestrator, npintaux/maestro, jggomez/expert-ai-developer-skills (context-guard-gate.js), Autonomous-Agentic-Workflows/antigravity-sdk-python-agent-workflow. Pi Agent Harness, ECC, AGY MCP per distribuzione e skill factory. Nessun sistema amministrativo autorizzazioni o storico indiscriminato decisioni avvocati.

## 24.4 Sessioni, strumenti e contesto

CodMate https://github.com/loocor/codmate : SwiftUI/AppKit Swift 6, Apache 2.0 dichiarata, Ghostty MIT ma embedding derivato Aizen GPL3 (THIRD-PARTY-NOTICES blob 146d26aa35f7622b775f41228660473fae868d36), progetto verso archiviazione. SessionIndexer blob 31f6c2abda66c4b8c8f6f5eed1be75e4db1cd00b, SessionTimelineLoader f72c87d4e440137f78facd14faa355167cabb119 (JSON non decodificabile ignorato), SessionActions cd09ad6fd427aa8da7303ccde54deb81916668c4, CodexConfigService 95daf79a68cea9ce2bc751a4fa2530a746fcd347 (scrittura TOML), SessionsDiagnosticsService c31c38488d0a2fad222748439f1691a756b35113, SessionIndexSQLiteStore f8379db23ab656868feb37434959248bb813f752 (cache ricostruibile), SessionCacheStore e722c89fbea7f2ae0de8a55aeaabfb72d37b44f5 (JSON, errori ignorati). Recuperare normalizzazione sessioni, timeline, diagnostica e viste; preferire API ufficiali; non prova continuità operativa. Antigravity adapter e fork non verificati.
MCPMate https://github.com/loocor/mcpmate : AGPL-3.0-only anche capability-store e llm; Cargo blob dd13ba1100b78a8efef86a5d56397cb8eec91671 Rust2024, rmcp=3.0.1, SQLx, Tokio; identity.rs f7d7d9603718511c4800595ee17746dc9e9bab3a SHA256 JSON canonico CapabilityRefId/CapabilityId/SurfaceManifestId; cache.rs 246022dd79042d9bdfd83dc6a3d30df46dccdbf6 raw/projection LRU, invalidazione, single-flight; bridge.rs fb77935684ae30ecd0b7ee0a258eec0c5fb26d1c stdio/HTTP, notifiche. Transparent/Hosted/Unify dichiarati. Priorità catalogo trasversale e proiezioni per ruolo, progressive discovery, confronto con SDK lazy tools. AGPL da qualificare, servizio separato non esenzione automatica; no import indiscriminato. Riduzione token da misurare, non inferire dalla cache.
ICM RinDig/icm-architect e Interpretable Context Methodology distinti da peaknr35/ICM-Memory-Agent; stage contracts, CONTEXT.md, walk test, routing sezioni. OpenViking gerarchia e L0/L1/L2 profondità distinta dai livelli R33, AGPL core e licenze SDK da qualificare. Claude Mem https://github.com/thedotmack/claude-mem e Antigravity Mem https://github.com/blackmoon87/antigravity-mem : search/timeline/get_observations, recupero progressivo, licenza per commit/fork (Claude Mem corrente dichiarata Apache2, precedenti AGPL); compressione locale e fedeltà da provare. Hermes per sessioni/checkpoint, non assimilare ripristino file a stato durevole. Memory: conversazione runtime, checkpoint cognitivo con questioni aperte, acquisizioni ancorate, ipotesi e dissensi; stato operativo separato e idempotente; Frame futuro unico patrimonio della pratica. No audit amministrativo, no memoria concorrente. Contesto con obbligatori deterministici, dipendenze, lessicale/semantico, rerank, decision models, scoperta autonoma e sufficiency gate. Piste da verificare: Self-RAG, Adaptive/Corrective RAG, active retrieval, Letta, Mem0, Zep/Graphiti, A-MEM. Context guard non può troncare materiali rilevanti.

## 24.5 Decision Tool, contraddittorio e apprendimento collettivo

Gemini Decisions e Jev come tool cognitivi invocabili dagli LLM, non solo router. Interfaccia neutra decide/assess/score, batch di proposizioni formulate dinamicamente, risposte strutturate con astensione/incertezza, calibrazione, correlazione errori e verifica originali. Distinguere microvalutazioni da giudizio giuridico o probabilità di vittoria. Fonti https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/ ; https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api?hl=it . API separata da abbonamento; prezzi/quote/SDK da riconfermare. Confrontare Gemini Decision, Jev e locali Clef/Laya/Decision router, embeddings, LLM; nessuna qualità equivalente dimostrata. Risorse obbligatorie mai escluse probabilisticamente.
L-MAD https://arxiv.org/abs/2607.09099 : miglioramenti fino a 8% riportati su legal textual entailment, over-deliberation drift; indipendenza iniziale, confronto mirato, fonti, dissenso irrisolto, nessun consenso forzato. L-MARS https://arxiv.org/abs/2509.00761 e https://github.com/boqiny/L-MARS : risultati riportati Citation F1 .13→.25, senza citazioni 34→13%, irraggiungibili <1% dopo Faith-Search; reperibilità non fedeltà; trasferibilità italiana non dimostrata, codice/licenze da ispezionare. Source Validator: esistenza, identificazione, fedeltà letterale, pertinenza, supporto, applicabilità; LegalQuants/ArtCraft per verifiche deterministiche. 
Brain canonico Constitution, Agent, Skill, Procedure, Decision, Knowledge, Template, Evaluation Library, Skill Factory, Runtime Adapters. Recuperare PCR approvate, non inventare o comprimere; separare Pignata/Cau. Skill MD/YAML, manifest, dipendenze, obbligatori, progressive, validazione schema e test. Learn/Hermes/Gembassy per proposte; Maestro/Pi/ECC/AGY per generazione; LegalQuants/L-MARS per metodo; GEPA/Meta-Harness/RRSI per ottimizzazione; Harvey/Stirrup/PCR-LAB per qualificazione. Apprendimento collettivo: skill, agenti, team, contraddittorio, procedure, contesto, strumenti, routing; piste DSPy/MIPRO/TextGrad/AgentSquare/AFlow/ADAS/AgentPrune da verificare. Test indipendenti e holdout, nessun auto-update produzione. Prima Hydrogen/Neon, poi altri runtime; qualità non compensabile.

## 24.6 Prove e vincoli

Prototipi comuni H01–H15: identità, delega runtime ufficiale, abbonamento, API, locale, scambio risultati, revisione indipendente, arresto coordinatore, quota, cambio runtime, obbligatori, fonti, consumi distinti, testi approvati, qualità finale. Fixture sintetica identica; fake executor e fault injection prima delle prove autenticate; cancellazione, effetti esterni idempotenti, nessun zombie, ripresa selettiva, niente downgrade. P0 Antigravity SDK, Strands AI Functions, Orkestra, PyModel, Maestro, Gembassy, L-MAD/L-MARS, LegalQuants e ArtCraft. P1 Hybrid Orchestrator, Claude Mem/OpenViking/ICM/MCPMate/CodMate/OpenHarness/AGY/Hermes/GEPA/Meta-Harness; P2 Basis/Octos/AgentsOS. REA/Craft Anything: isolare Coordination Kernel, Runtime Adapters, Brain Compiler, Context Navigator, Professional Verification; analisi licenze e dipendenze per file/commit, compilazioni isolate e test differenziali; nessuna acquisizione automatica presunta. Frame differito, SwiftUI da dimensionare dopo MCP Apps, Workspace MCP ufficiali dove sufficienti, PEC/PCT/firma/ArtCraft indispensabili. Non modificare main né impegnare spesa. 
Fonti ulteriori da conservare: https://arxiv.org/abs/2612.15688 (AgentsOS, dato 10000 agenti/643 MB dichiarato, non inferenza); https://github.com/curtisalexander/mlx-pi ; https://github.com/microsoft/markitdown ; https://github.com/docling-project/docling ; https://github.com/docling-project/docling.rs ; https://github.com/opendataloader-project/opendataloader-pdf ; https://developers.google.com/workspace/guides/configure-mcp-servers ; https://codelabs.developers.google.com/google-workspace-mcp-antigravity ; https://notebook.google.com/notebook/0e5d34e8-6086-4812-a889-50223e03058b (contenuto privato non consultato direttamente).
Stato: audit statici parziali e documentazione, non compilazioni o benchmark autenticati. Non attribuire al CANTIERE risultati non verificati. La cartella Drive R33 esiste ora (1znVhuMF_LxgBBlz9A8rajs1wbwgTy4Z2); non cancellare precedenti documenti o evidenze prima del consolidamento. 
