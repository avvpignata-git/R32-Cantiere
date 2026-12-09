# R32 – Dossier v0.9 – CANTIERE cloud

PCR Legal | 8 dicembre 2026 | DIREZIONE ARCHITETTONICA

## 0. Decisione sopravvenuta e prevalenza

Lo Studio ha deciso l'esclusione di MiniLap e NUC dall'infrastruttura sperimentale ordinaria, il trasferimento dello sviluppo e del collaudo nel cloud, la preferenza per Antigravity a parità di condizioni e l'impiego di GitHub pubblico per i materiali tecnici pubblicabili. La topologia finale Apple e l'intero perimetro professionale restano invariati. Il CANTIERE deve essere autonomo: nessuna amministrazione ordinaria di macchine, terminali o trasferimenti manuali a carico di Carlo. Solo autorizzazioni personali iniziali inevitabili e decisioni riservate. Le nuove determinazioni prevalgono su ogni previsione incompatibile delle versioni anteriori, in particolare v0.8 §§10, 11, 13–15 e piano 01 A0–A3/B1/B6. Il testo integrale della v0.8 è conservato in appendice senza alterazioni; v0.7 e tutti i delta e LAB restano fonti per le parti compatibili. Non è una riduzione dei requisiti né una variante contrattuale della fornitura.

## 1. Configurazione minima

GitHub è l'autorità dei sorgenti e della coda tecnica (Issues, branch, PR, Actions, release). Antigravity Remote Agents è il primo candidato a esecutore e Director, con Automations, Swarm e strumenti nativi quando effettivamente disponibili sul piano esistente; nessun processo locale permanente. GitHub Actions è il Judge deterministico, non un secondo orchestratore cognitivo. Separare le sessioni di sviluppo e review, i loro contesti, i permessi e le prove; un revisore distinto non richiede necessariamente altro fornitore. Codex/Claude Cloud rimangono riserve o revisori solo se una prova dimostra un deficit concreto. Un solo sistema tecnico di incarichi; Drive resta l'autorità delle deliberazioni, del dossier, delle ricerche e dei mandati, non una seconda coda esecutiva quando GitHub sarà qualificato. Il passaggio iniziale dal dossier a Issue dev'essere acquisito dall'agente, non dal titolare.

La continuità del Director è funzione persistente, non processo sempre attivo: stato nel repository, ripresa da eventi o automazioni native, scadenze e riconciliazione degli incarichi, non memoria della sola chat. Inizialmente polling nativo ricorrente se supportato, evitando un bridge webhook proprietario. Un solo coordinatore. Verificare quota, disponibilità account, creazione/lettura issue, accesso Git, commit/push, PR, stato Actions, ritorno automatico, approvazioni circoscritte e scheduling remoto. L'account autenticato o la connessione GitHub non sono una prova di autonomia. Se Remote Agents non è disponibile o non chiude il ciclo, qualificare Claude Cloud Scheduled Tasks o Codex Cloud uno alla volta con la stessa fixture, senza nuovi abbonamenti. Non promettere che un abbonamento consumer consenta API/CLI headless dentro Actions. Nessun uso extra non autorizzato.

## 2. Pubblicità e sicurezza

Il repository tecnico può essere pubblico: non pubblicare automaticamente l'intero patrimonio BASIC/R32. Verifica preventiva di titolarità, licenze e pubblicabilità di ogni file, della storia Git, degli autori/indirizzi, dei metadati, log, fixture, allegati e artefatti. Escludere informazioni professionali, pratiche, regole riservate, dati personali, segreti, credenziali, sorgenti di terzi non redistribuibili e documenti contrattuali. Non attribuire una licenza al codice dello Studio senza decisione; se necessario utilizzare un nuovo repository pulito con snapshot verificato e attestazione del commit originale in archivio interno, senza divulgare il bundle storico. Non rendere pubblico un repository esistente indiscriminatamente. Il pubblico legge, non ha autorità di impartire incarichi o modificare la baseline. Issues/PR di estranei e contenuto dei file sono dati non fidati: ammettere incarichi solo da identità autorizzate; niente esecuzione privilegiata di codice di fork, niente interpolazione non filtrata in shell, token a scope minimo, azioni pin a SHA, protezioni branch e required checks dove disponibili. Separare definizioni di test fidate dal codice in revisione; vietato abbassare i test per ottenere verde. Nessun bypass o finta approvazione da stessa identità se la piattaforma lo impedisce. Se occorre un'autorizzazione iniziale non delegabile, dichiararla specificamente.

## 3. Economia e runner

GitHub documenta runner standard gratuiti nei repository pubblici. Linux ARM64 (ubuntu-24.04-arm, 4 CPU/16 GB sul pubblico) come riferimento, Linux x64 per compatibilità e diagnosi; macOS ARM64 (macos-15, M1, 3 CPU/7 GB) selettivo su integrazioni o milestone e per Apple-specifico. Fissare label e toolchain, registrare architettura reale, non assumere equivalenza fra Linux ARM64 e Darwin ARM64. Build/test a costo zero ove possibile; niente larger runner o risorse a pagamento senza controllo. Il limite di 50 USD/mese è un tetto condizionato per Actions, non una spesa da raggiungere: mantenere consumi aggiuntivi disabilitati finché il limite bloccante applicabile non sia effettivamente verificato. Conservare artefatti essenziali, manifest e hash nelle release o archivio autorizzato; non affidarsi alla sola retention temporanea dei log. Misurare quote agenti, storage e costi effettivi. Timeout, concurrency e cancellazione di run obsoleti; evitare loop che esauriscano le quote. La documentazione commerciale non prova il piano dello Studio. Prezzi/riserve da verificare prima di qualsiasi uso fatturabile.

Fonti primarie consultate: https://antigravity.google/docs/remote-agents/ ; https://antigravity.google/docs/commands/automation/ ; https://docs.github.com/en/actions/reference/runners/github-hosted-runners ; https://docs.github.com/en/actions/concepts/security/github_token ; https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow . Non assumere che push o PR creati con GITHUB_TOKEN in un workflow attivino automaticamente altri workflow: verificare gli eventi, l'identità, i permessi e gli eventuali gate di approvazione.

## 4. Invarianti del prodotto e riduzione degli intermediari

Restano Core Rust/Axum/Tokio/Rusqlite/SQLite WAL come indirizzo vigente, Frame/Archive/Company Brain indipendenti, 14 ruoli professionali, Case Director per pratica, MITL, integrità e tracciabilità delle fonti, parità dei soci, agenda e ingresso unificato, tutte le 35 aree, eSAW/PCT, neutralità dei modelli, qualificazione prioritaria ArtCraft e Google come infrastruttura operativa. Il software deve operare senza LLM nelle funzioni deterministiche. Nessun dato reale nel CANTIERE. Il Mac Studio e i due MacBook restano destinazione finale, senza dipendenza obbligatoria di produzione da GitHub o dagli agenti cloud. Distinguere verifiche software cloud da installazione/restore/risorse/dispositivi reali Apple.

Si revocano gli incarichi di preparazione/installazione/collegamento MiniLap e NUC, compresi A0/A1 r1 e riprese Ubuntu, Mint, Proxmox, accesso remoto locale, Wi-Fi e SSH al laboratorio. Non cancellare macchine, dati o evidenze. Accantonare scheduler, Sidecar locali, tunnel, coordinatori multi-harness, A2A/ACP adapter, SuperQode/Factory e Claw Orchestrator per il solo CANTIERE, salvo deficit dimostrato; rimangono candidati per l'architettura professionale. Non eliminare capacità o LAB per semplice cambio di topologia. Il Director tecnico non coincide con Case Director. SCOUT e DELIRI conservano i propri mandati e l'architettura parallela resta non vincolante.

## 5. Raccordo delle evidenze e passaggio operativo

Patrimonio LAB-00: recupero sorgenti circoscritto, 301 hash attestati, nessun backup integrale; mantenere archivio originale su Drive. B1: commit 2bb0debee4e78056984f1644150531aa94763f52, 24/24 HTTP/SQLite riprodotti in cloud Linux e mutation test sul controllo versione. SHA256 del pacchetto sorgenti/evidenze a5f467b9ebee7f8910d3d1f45782edd79a89f8adfbbf8918dbe61039f56ace58. Non è autenticazione di produzione, prova Apple, LAB-17 completo, né C4/C5. Nessun reset del lavoro. Prima riproduzione B1 in CI, confronto manifest, poi INC-01 solo dopo specifica PEC v1.1 verificata; non introdurre migrazioni PEC controverse dalla v1.0. Gate C0–C5 riformulati nel piano 02, conservando prove sostanziali di autonomia, incluse interruzioni e 24h; non dichiarare l'interruzione di una VM gestita equivalente al reboot fisico Apple. Il nuovo mandato A0/A1 cloud sostituisce la procedura locale, non aggiunge una seconda coda. Nessun nuovo LAB.

Rapporti SCOUT 01–04 e ramo alternativo v0.1 acquisiti come proposte documentali (K18 layout separato, BagIt export, comparazione DOCX e verifica PDF.js), non nuove adozioni; possono essere qualificati nelle fixture esistenti. Non costituiscono presupposto al bootstrap.

## 6. Stato e limiti della Direzione

Decisione del titolare su cloud, Antigravity preferenziale e pubblicità tecnica acquisita. La fattibilità dei servizi è documentale. Non sono stati creati repository, autorizzate connessioni, attivati agenti Antigravity, avviati workflow o impostati budget su GitHub in questa sessione. Non sono provate disponibilità Remote Agents sul conto LAB, esecuzione autonoma o costo zero effettivo. Il deposito non attiva da sé altra chat. I precedenti file Drive restano immutati. La v0.8 integrale che segue è archivio della base precedente e non va usata per riattivare la topologia locale revocata.

---

# Appendice: testo integrale della v0.8 (storico, subordinato alle disposizioni sopravvenute)

# R32 – Dossier v0.8 – Quadro architettonico di convergenza

PCR Legal | 7 dicembre 2026 | DIREZIONE ARCHITETTONICA → Studio, DELIRI CREATIVI, CANTIERE R32 e Director.

## 0. Statuto e gerarchia documentale

Questa versione è il quadro di convergenza successivo al dossier v0.7 e al Mandato di convergenza e piano sperimentale 01. Non è una v1.0 definitivamente deliberata. La sezione architettonica espone la configurazione preferenziale attuale; le decisioni espresse dello Studio prevalgono sulle incompatibili previsioni anteriori, le proposte DELIRI sono recepite come preferenze di prova, comparatorî o riserve, non come adozioni. Restano ferme le precedenti deliberazioni compatibili, i requisiti professionali, i 52 LAB (00–51) e i 51 gruppi K, con gli identificativi e i criteri originari; nessun nuovo LAB o gruppo autonomo. La matrice delle 35 aree, le fonti contrattuali, i criteri di collaudo, le licenze, le autorizzazioni e le condizioni economiche continuano a valere nei rispettivi ambiti.

La v0.7, conservata integralmente su Drive e verificata localmente per SHA-256, non viene riscritta, abbreviata o concatenata ancora una volta. Si conserva come archivio integrale della ricerca, fonte dei dettagli tecnici e dei criteri non modificati. I due delta DELIRI del 7 dicembre e il mandato 01 rimangono separatamente conservati con gli ID originali. Questa versione è un quadro di riferimento prevalente per le sole decisioni e preferenze qui individuate, non una sostituzione delle fonti. Le preferenze di seguito formulate per la convergenza richiedono le prove e, ove non già deliberate, la decisione dello Studio. Il deposito non attiva altre chat, non autorizza spese, interventi sui dispositivi, trattamento di fascicoli reali o varianti della fornitura.

Fonti di riferimento e registro di ricezione: §12. Raccordo degli incarichi, delle decisioni e delle prove: §§13–15. Il recap architettonico autonomo per revisione esterna è distinto dal presente dossier.

## 1. Obiettivo e criteri di progetto

R32 è l'infrastruttura digitale e cognitiva di uno studio legale italiano composto da due avvocati. Deve integrare il lavoro amministrativo, la gestione delle pratiche, la ricerca giuridica, l'analisi probatoria, la strategia difensiva, la redazione e la revisione degli atti. L'obiettivo è un ambiente professionale nativamente agentico, non un gestionale tradizionale al quale sia aggiunta una chat AI, né una collezione di applicazioni agentiche indipendenti.

La fase di ricerca espansiva è conclusa. Si cerca la configurazione più semplice da mantenere che soddisfi le esigenze effettive. Una tecnologia nuova deve sostituire un componente, eliminare sviluppo proprietario o colmare una lacuna concreta. Niente sovrastrutture enterprise sproporzionate, compartimentazione artificiale fra i due soci o duplicazione di autorità. Entrambi gli avvocati hanno pari accesso al patrimonio professionale; gli agenti hanno accessi circoscritti al mandato. Restano inderogabili gli obblighi giuridici, il segreto professionale, la verificabilità delle fonti e il controllo umano degli effetti riservati.

**Stati delle scelte:** D = decisione dello Studio; P = preferenza architetturale da collaudare; C = comparatore o candidato subordinato; R = riserva, fuori dalla configurazione iniziale. Le preferenze di strumenti non sono attestazioni di disponibilità, adozione produttiva o autorizzazione di spesa. Le capacità riportate dai produttori richiedono riscontro nella versione e nell'account effettivi.

## 2. Architettura logica

Cinque responsabilità, non cinque applicazioni o microservizi obbligatori:

| Sistema | Funzione |
|---|---|
| R32 Core | Autorità transazionale, stato canonico, autorizzazioni, effetti e regole deterministiche |
| R32 Brain | Patrimonio di conoscenza: Archive, Frame, istruzioni e competenze della Company Brain; accesso ai documenti di lavoro |
| R32 Intelligence | Organico professionale, Case Director, coordinamento, routing e risorse cognitive |
| R32 Workspace | Superfici di lavoro degli avvocati, editor, revisione, consultazione e componenti interattivi |
| CANTIERE R32 | Sviluppo, integrazione, collaudo, manutenzione, Skill Factory; separato dal prodotto professionale |

Il sistema deve mantenere consultabili fascicoli, agenda, posta, termini, documenti e decisioni anche senza disponibilità dei modelli AI. L'ambiente di sviluppo non è una dipendenza del prodotto. I tre domini funzionali sono: amministrazione deterministica, cognizione locale, cognizione frontier isolata. La comunicazione fra domini è governata da contratti e autorizzazioni, non da accesso indiscriminato al filesystem.

```mermaid
flowchart TD
  U[Due avvocati] <--> W[Workspace: host nativi, editor e viste PCR]
  W <--> C[Core Rust: comandi e autorizzazioni]
  W <--> I[Intelligence: Case Director e specialisti]
  I <--> C
  B[Company Brain: istruzioni e skill versionate] --> I
  C <--> DB[(SQLite canonico)]
  C <--> AR[Archive immutabile]
  DB --> FR[Frame JSON e viste HTML]
  FR --> W
  AR --> X[Estrazione e indici derivati]
  X --> I
  E[Posta, PEC, WhatsApp, telefono] --> C
  I <--> L[Modelli locali]
  I <--> F[Modelli frontier autorizzati]
  C --> O[Effetti applicativi autorizzati]
  T[CANTIERE separato] -.-> C
  T -.-> B
  T -.-> W
```

## 3. Core e persistenza: indirizzo deliberato

**Rust / Axum / Tokio / SQLite** per il nucleo deterministico; Python per elaborazione cognitiva, documentale e integrazioni; TypeScript per le interfacce web. La preferenza è tecnica e soggetta a collaudo, non dettata dal linguaggio del fornitore. Evitare due Core completi concorrenti. Python/FastAPI rimane il riferimento contrattuale originario e un eventuale comparatore circoscritto, non una seconda implementazione obbligatoria. Le questioni di variante della fornitura si trattano separatamente.

Core sottile, preferibilmente un unico servizio modulare iniziale: registro dei comandi, identità e autorizzazioni, transazioni, controllo della versione, acquisizione e integrità delle fonti, stato degli incarichi, approvazioni, termini, registro degli effetti e ricevute. SQLite locale come unica autorità dello stato; WAL non sincronizzato su Drive o Syncthing. REST/SSE, JSON tipizzato e MCP come interfacce; MCP è una facciata, non la fonte delle autorizzazioni. Adattatori Python o nativi dei prodotti per le capacità esterne.

Gli agenti leggono il contesto autorizzato e formulano proposte strutturate. Solo il Core applica le modifiche canoniche, verificando identità, scope, versione di base, dipendenze, idempotenza e approvazioni necessarie. Effetti esterni tramite outbox e ricevute; esito incerto da riconciliare prima di ripetere l'operazione. Le approvazioni del tool o dell'harness non equivalgono a quelle professionali. Le operazioni riservate sono confermate dall'avvocato con un percorso deterministico; firma e deposito restano personali. I termini processuali richiedono regole e verifiche deterministiche validate, non il consenso di due LLM.

La persistenza degli incarichi e la ripresa dopo interruzioni devono avere un'autorità unica. Prima scelta: Core/SQLite e meccanismi nativi ove sufficienti. DBOS, Temporal, Restate sono riserva per un deficit dimostrato, non componenti da installare preventivamente. Audit e backup indipendente con restore verificabile, senza introdurre una piattaforma di governance enterprise.

## 4. Patrimonio informativo e memoria

| Componente | Autorità e ruolo |
|---|---|
| Archive | Originali e allegati immutabili, hash, provenienza, acquisizioni distinte, versioni e riferimenti puntuali |
| Frame | Memoria strutturata di ogni pratica: stato autorevole in SQLite, esportazione `frame.json` direttamente leggibile da tutti gli agenti, vista HTML comune |
| Workspace | Bozze, elaborazioni, proposte e versioni documentali; un solo editor master per atto, collegamento alla versione acquisita e a quella approvata |
| Company Brain | Istruzioni, metodo forense PCR, profili, skill, template e design system versionati; Markdown/Git, Obsidian candidato come editor umano. Le regole approvate già su Drive restano autorevoli fino a migrazione espressa |

Il Frame comprende pratiche, soggetti, fonti, locator, asserzioni, eventi, interazioni, questioni, elementi probatori, autorità giuridiche, argomenti, strategie, atti, incarichi, decisioni e copertura documentale. Distingue fatti documentati, dichiarazioni, allegazioni, contestazioni, inferenze e ipotesi. Le fonti favorevoli e contrarie sono entrambe conservate; un cambiamento di fonte invalida o segnala per riesame le conclusioni dipendenti. Distingue data dei fatti e data di acquisizione della conoscenza. Non confondere il Frame con i log di chat, né con la memoria privata di un modello.

Indici e rappresentazioni cognitive devono essere ricostruibili dagli originali e dal Frame. FTS5 e ricerca semantica locale su SQLite come base preferenziale; PageIndex come primo comparatore di ricerca documentale strutturata. Graphiti, LightRAG/GraphRAG, OpenViking, Letta, Mem0, MemOS, Cognee e Qdrant sono riserva, non seconde memorie canoniche. RAG non sostituisce la lettura integrale quando richiesta. Docling e OCR locale (Apple Vision ove disponibile) come primi candidati; MinerU e altri parser solo per lacune misurate. Whisper per trascrizione, sempre conservando il vocale originale.

## 5. Organico professionale e modello di cooperazione

Ruoli permanenti come profili di competenza, istruzioni, permessi, criteri di qualità e strumenti; non processi residenti né modelli fissi. Il Case Director è costituito per ciascuna pratica, coordina l'intero fascicolo e gli atti, conserva stato e mandato, seleziona gli specialisti e consolida le proposte. Non esiste un Act Director separato. Gli avvocati decidono la strategia e gli effetti riservati.

| Ruolo | Compito |
|---|---|
| Chief of Staff | Carichi, priorità e raccordo fra pratiche |
| Case Director | Direzione della singola pratica, piano e coordinamento |
| Secretary | Acquisizione, anagrafica, agenda e triage |
| Evidence Analyst | Fatti, prove, contraddizioni, lacune e locator |
| Legal Researcher | Ricerca normativa e giurisprudenziale, fonti integrali e contrarie |
| Legal Strategist | Tesi, alternative, rischi e strategia |
| Act Writer | Redazione delle parti affidate |
| Act Reviewer | Completezza, correttezza e modifiche circoscritte |
| Defence Reviewer | Coerenza difensiva, domande, prove, oneri e preclusioni |
| Devil’s Advocate | Critica delle tesi e controargomentazione |
| Source Validator | Esistenza, vigenza, corrispondenza e pertinenza delle fonti |
| Style Editor | Stile PCR, senza tagli o riscritture non autorizzate |
| Document Formatter | Stili, indici, note, numerazione e impaginazione |
| Document Controller | Versioni, produzioni, allegati e pacchetto finale |

Gli incarichi temporanei indicano obiettivo, fonti/versioni, ruolo/skill, scope, criteri, budget, dipendenze, risultato, revisore ed evidenze. L'organico è indipendente dai prodotti che materialmente eseguono il lavoro. The Council (Collegio) raccoglie tesi indipendenti e dissensi prima del confronto; non sceglie la strategia per maggioranza. Night Shift è lavoro programmato di lettura, estrazione, controllo delle lacune e proposte di aggiornamento, preferibilmente locale. Sono modalità di lavoro, non nuovi sottosistemi.

Il Conductor è una funzione logica di coordinamento cognitivo (quale risorsa, incarico, contesto, parallelismo, verifica e stopping), non un superiore del Case Director né un nuovo componente obbligatorio. La funzione può inizialmente essere svolta dall'harness nativo e da regole semplici. Sakana Conductor/TRINITY sono riferimenti scientifici; Amalia, LLMRouter, LangGraph e router appresi restano in riserva finché emerge una lacuna reale.

## 6. Google come infrastruttura operativa; neutralità dei modelli

Decisione di indirizzo: Google principalmente come ecosistema operativo, non come intelligenza privilegiata. Google Workspace per collaborazione, Drive, Calendar, Tasks, posta ove pertinente, Docs/Slides se scelti. Una sola agenda e una sola autorità per ogni dato; proiezioni Google degli stati professionali governati dal Core. Google AI Studio candidato per prototipazione visuale, prove multimodali e trasferimento dei sorgenti al CANTIERE; nessuna dipendenza obbligatoria in produzione. Workspace Studio prima prova per automazioni amministrative native (trigger, triage, smistamento proposto, rapporti, attività), rispetto a n8n/Windmill in riserva. Preferire MCP/API/CLI ufficiali, senza duplicare connettori equivalenti e senza presupporre la disponibilità di tutte le operazioni.

**Antigravity** è il primo ambiente da qualificare per il CANTIERE e il primo candidato a offrire anche una superficie di lavoro professionale. Riutilizzare le capacità native prima di sviluppare un orchestratore, uno scheduler, un gestore sessioni o un Control Plane. Non confondere Antigravity con Gemini: modello, ruolo, harness, autorizzazioni e memoria restano separati.

| Capacità Antigravity da qualificare | Lavoro che potrebbe evitare |
|---|---|
| Orchestrator (pianificatore/esecutore), subagents | Coordinamento cognitivo personalizzato e deleghe ad hoc |
| Boost, Swarm, Teamwork, Dynamic Workflows | Orchestratori paralleli e grafi proprietari per approfondimenti, lavoro parallelo, incarichi lunghi e procedure |
| Sidecars, Automations, Hooks, CLI headless | Scheduler, supervisore locale, trigger e ponti ridondanti; resta l'autorità canonica della coda |
| Remote Control | Gestione proprietaria di sessioni e controllo remoto; non sostituisce l'accesso professionale offline |
| Remote Agents | Esecuzione cloud tecnica, distinta dall'accesso al server locale |
| Knowledge Work e progetti | Prima superficie agentica per pratiche, senza duplicare Archive/Frame/Brain |
| MCP Apps e visualizzatori | Ospitare viste interattive PCR, ridurre lo sviluppo di una shell completa |
| /learn e importazione configurazioni | Proposte di skill e riduzione delle duplicazioni, sempre sotto il ciclo di approvazione della Brain |

Le funzioni elencate sono candidature di riuso, da verificare per versione, piattaforma, account, licenza, invocazione programmatica, limiti, durata e ripresa effettiva. Un processo persistente non dimostra uno stato di incarico durevole; il pianificatore che controlla il proprio worker non equivale a revisione indipendente. L'uso di Antigravity non deve vincolare Core, Archive, Frame o Brain a formati privati.

OpenCode è candidato complementare o alternativo per l'esecuzione multimodello e locale, non un secondo sistema di orchestrazione da adottare necessariamente. Claude Code e Codex come canali nativi e revisori indipendenti dove qualificati. Orca è il comparatore preferenziale per un deficit reale di coordinamento multi-harness; T3 Code, Hermes, OmO, MausBot, Goose, OpenHands, JARVIS/OpenJarvis sono riserva o fonti di componenti. Nessun accumulo di tre Director, tre code o tre Control Plane.

## 7. Routing cognitivo e costi

Tre livelli: L0 strumenti deterministici, L1 inferenza locale centralizzata, L2 frontier mediante canali autorizzati. Routing per competenza, qualità, riservatezza, contesto, quota, latenza e condizioni d'uso. Nessun primato di modello per appartenenza a un fornitore.

- L1: Mac Studio Apple Silicon, runtime oMLX/MLX candidato preferenziale; vllm-metal e llama.cpp comparatori. Modelli da scegliere con prove giuridiche italiane, non solo benchmark di coding. Un generativo principale iniziale, servizi percettivi/embedding/ASR secondo risorse. Niente inferenza mobile o cluster distribuito iniziale.
- L2: base deliberata ChatGPT Plus, Claude Pro, OpenCode Go (Kimi, GLM e MiniMax a pari priorità massima; DeepSeek e Qwen a priorità alta). Google AI Pro/Antigravity da considerare nel perimetro effettivamente disponibile, senza assumere gratuità o nuove sottoscrizioni. Gemini 4 Neon da confrontare con GPT e Claude su identica pratica; l'esperienza negativa dello Studio su Gemini 3 non prova l'esito di Neon. Langdock prova personale comparativa, non ulteriore abbonamento già scelto. Fugu non prioritario. Regolo e piani separati dei produttori cinesi esclusi nella configurazione corrente.
- Vincolo economico: circa 50 EUR/mese come base cognitiva elastica, non tetto assoluto e non identità contabile con 50 USD; nuovi canoni solo se motivati e approvati. Nessun addebito LLM ulteriore a consumo; ammesse API incluse nel canone, solo per uso autorizzato e senza Extra Usage. LiteLLM solo se necessario per endpoint locali o espressamente ammessi. Esaurimento quota: sospensione/coda o fallback autorizzato e registrato. Niente estrazione token, proxy di abbonamenti o aggiramenti.

Prima di dati professionali: verificare condizioni d'uso, DPA ove applicabile, riservatezza, localizzazione/trasferimenti, retention, training, sub-responsabili e scope effettivi per account/modello. La disponibilità in un piano coding non implica legittimità dell'uso giuridico o non presidiato. Dati sintetici per il CANTIERE. Pseudonimizzazione e controllo egress secondo policy; proporzionalità, non compliance inventata.

## 8. Workspace e applicazioni ArtCraft

La UI è permanente nella grammatica grafica, dinamica nella composizione e deterministica negli effetti autorizzati. Privilegiare applicazioni già esistenti e componenti ospitati negli host AI; conservare una scrivania deterministica minima per posta, agenda, fascicolo, ricerca, decisioni, approvazioni e offline. HTML stabile del Frame accessibile anche senza AI; catalogo unico di componenti tipizzati con locator e link risolti dal Core. Le viste generate non possono eseguire codice arbitrario o approvare operazioni riservate.

| Capacità | Preferenza di prova e alternative |
|---|---|
| Scrivania cognitiva | Knowledge Work/MCP Apps nativi; Odysseus comparatore se lacune concrete, Open WebUI riserva |
| Prototipazione UI | Google AI Studio → sorgenti esportabili → CANTIERE; non applicazione permanente né API a consumo |
| Design system | Astryx/riuso selettivo dei componenti PCR; nessuna migrazione frontend imposta |
| Composizione adattiva | OpenUI primo candidato, A2UI comparatore; AG-UI soltanto se serve il trasporto eventi; non tre renderer concorrenti |
| Diagrammi | Archify/renderer PCR; Notebook Interactive Sites comparatore per viste informative, non UI autorizzativa |
| Collaudo visivo | Chrome DevTools MCP; Playwright per regressioni ripetibili; Modern Web Guidance come skill tecnica, non nuovo sottosistema |
| Presentazioni | PPT Master e Google Slides/Notebook, confronto su modello PCR, output modificabile e PDF offline |

**Scelta dell'editor riaperta:** Google Docs e WordCraft sono alternative di pari dignità da confrontare; non si assume più Docs come vincitore definitivo. Docs offre collaborazione nativa, WordCraft promette controllo del DOCX e accesso programmatico: capacità da qualificare, non equivalenza già dimostrata. Un solo master per atto. Prova con un atto rappresentativo: foglio/seguifoglio, note, numerazione, indice, citazioni, produzioni, impaginazione, revisioni e concorrenti, esportazione PDF e round-trip DOCX. Nessun taglio del testo approvato. Il requisito finanziato Word/task pane resta distinto dalla scelta interna.

Revisione: Plannotator candidato prioritario; OpenCodeReview riferimento metodologico per rilievi strutturati, revisione indipendente ed eventi; `review.json` derivato dallo stato governato dal Core. Ogni proposta ha originale, modifica, motivazione, fonti, ancora e versione; l'avvocato approva/rifiuta/modifica singolarmente. Rifiuti persistenti, consenso invalidato se cambia il testo proposto, patch deterministica sulla versione esatta, conflitti/ambiguità bloccati, originale e parti estranee immutati. Nessuna riscrittura integrale dopo il consenso. Preservare ID, URL, cartella e permessi dei documenti nativi ove applicabile.

MailCraft è candidato a client unificato per email e PEC, già utilizzato dallo Studio ma non completamente qualificato. Verificare storico, allegati, ricerca, più caselle, ricevute PEC, esportazione; evitare UI posta proprietaria se sufficiente. Il client umano è distinto dall'adattatore di acquisizione del Core. PdfCraft candidato per visualizzazione/annotazione/manipolazione PDF, non per sostituire originali, firme, verifiche e deposito. Nessuna adozione indiscriminata della famiglia ArtCraft, nessuna API o MCP presunta. OnlyOffice, Collabora, SuperDoc e altri editor in riserva. Nessuna migrazione di posta implicita.

## 9. Acquisizione unificata, ricerca giuridica e NotebookLM

Ogni comunicazione rilevante del cliente deve essere acquisibile senza copiatura manuale: email, PEC, WhatsApp, telefonate, vocali, allegati, comunicazioni in uscita. Tutte le email visibili, IA propone classificazione, PEC e ricevute conservate, nessuna cancellazione non autorizzata. Un solo ingresso logico durevole: adattatore → Archive → estrazione/classificazione → proposta di patch Frame → validazione del Core → Case Director. Identificativi, direzione, data, mittente, hash e versioni; deduplica, edit/revoche, errori, lacune e riconciliazione. Whisper come derivazione dei vocali. Nessun invio automatico, né WhatsApp come console agenti o chatbot pubblico.

WhatsApp è una funzione deliberata, gateway non scelto. Percorso ufficiale Meta Coexistence da verificare per primo, preservando ove possibile numeri e smartphone; OpenWA, WAHA e Waxum comparatori, Evolution API/Bridge residuali. Verificare condizioni, disponibilità, storico, media, sicurezza e rischi dei protocolli non ufficiali prima dei numeri reali. Keliweb operativo fino a migrazione autorizzata; Workspace Studio per automatismi amministrativi nei servizi coperti, non presume PEC o WhatsApp.

Ricerca giuridica: Simpliciter e fonti ufficiali, giurisprudenza integrale, vigenza, citazioni puntuali e pertinenti, controllo di fonti avverse e inesistenti. Adattatori normativi solo se affidabili. eSAW-Legal e PCT sono requisiti mantenuti; firma/deposito personali. Onboarding e portale clienti isolati, anagrafica canonica e verifica conflitti; docassemble solo se riduce lavoro rispetto a form/template.

NotebookLM/Gemini Notebook è candidato derivato per interrogazione di un corpus selezionato, analisi con fonti, eventuali presentazioni e viste interattive. Un notebook per pratica è ipotesi, non vincolo. Mappare notebook/source ID a case_id, documento/versione/hash e scope. API/MCP ufficiali di gestione fonti da distinguere dalla query e dagli artefatti programmatici, che nelle ricerche pregresse non risultavano integralmente disponibili. Non presumere import diretto di Drive/Docs né supporto Workspace. Nessuna dipendenza della ricerca professionale da funzioni in roadmap; mantenere catena locale e portabilità. Notebook non è Archive, Frame o Core.

## 10. CANTIERE, Skill Factory e topologia

CANTIERE separato per codice, dati sintetici, account, ambiente e autorizzazioni. Director tecnico coordina incarichi e risultati, distinto dal Case Director. Una sola coda tecnica, Git come autorità dei sorgenti; GitHub privato come preferenza per Issues/PR/Actions/release e collaborazione tecnica, Drive come deposito autorevole dei dossier/mandati e possibile trasporto transitorio già sperimentato in cloud. Nessuna duplicazione di coda, nessun fascicolo cliente o segreto nei repo tecnici. Antigravity nativo come prima prova; un adattatore locale minimo se necessario, non un nuovo stack completo. Superpowers candidato metodologico, Judge deterministico, revisore indipendente, Git worktrees con reale isolamento, commit/versione e test verificabili. Nessuna promozione da un semplice report di riuscita.

Skill Factory è un processo permanente, non necessariamente un servizio software: catalogo esterno in quarantena, PCR Technical Skills, PCR Professional Skills, audit, confronto, adattamento, validazione, promozione, versioni, regressioni e rollback. Agent Skills Standard e generatore neutrale dei profili AGENTS.md/CLAUDE.md/GEMINI.md/SKILL.md. CLI-Anything candidato per produrre adattatori mancanti, dopo avere preferito API/CLI ufficiali; /learn di Antigravity può proporre, mai modificare autonomamente le regole approvate. Nessuna installazione indiscriminata di raccolte. Conservare il metodo giuridico e l'approvazione umana delle istruzioni.

Topologia deliberata, rettificata il 7 dicembre: MiniLap (CHUWI) = postazione di sperimentazione; NUC 16 GB = server provvisorio per prove client-server; MiniPC N100 32 GB = PC personale, fuori R32; Mac Studio = server definitivo, due MacBook = postazioni dei soci. Smartphone e tablet = terminali, con consultazione documentale offline per le udienze. Non confondere NUC e N100. Nessun nuovo acquisto richiesto per il laboratorio. Il dimensionamento Apple definitivo e l'eventuale incremento RAM/SSD dipendono da misure, senza inferenza distribuita prematura. LAN/Tailscale o collegamento privato equivalente, backup indipendenti e restore. Preservare continuità amministrativa e accesso offline ai documenti necessari; non replicare il DB canonico sui terminali.

## 11. Convergenza: configurazione di riferimento e riserve

| Funzione | Indirizzo preferenziale | Da accantonare nella prima configurazione |
|---|---|---|
| Nucleo | Rust/Axum/Tokio/SQLite | Secondo Core Python integrale; microservizi preventivi |
| Coordinamento | Antigravity nativo + minimo adattatore | LangGraph, Amalia, LLMRouter, Conductor autonomo, CrewAI, ADK, Microsoft Agent Framework salvo deficit |
| Durabilità | Core/SQLite e funzioni native qualificate | Temporal, Restate, DBOS finché non necessari |
| Control Plane | Antigravity; Orca solo per deficit multimodello | T3, MausBot, OmO, Hermes e altri stack paralleli |
| Amministrazione | Workspace Studio e adattatori ufficiali | n8n/Windmill salvo lacune; Gemini Tasks sospeso per disponibilità da accertare |
| Documenti | Docs vs WordCraft; MailCraft/PdfCraft candidati | Editor e client proprietari duplicati |
| Memoria | Archive/Frame/Brain, SQLite e indici derivati | DMS concorrenti, AppFlowy, database vettoriale autonomo, memoria autonoma degli agenti |
| UI | Host nativi, componenti PCR e HTML stabile | Odysseus solo per deficit, Open WebUI riserva; Lovable/Bolt non necessari se AI Studio sufficiente |
| Inferenza | Locale Apple + frontier in abbonamento | PocketPal, exo, MiniMesh, interi stack ODS; ODS come riferimento amministrativo |
| Strumenti specifici | Whisper/FFmpeg, Docling, skill pertinenti | AutoClip ridondante; Blender residuale; video-explainer non necessario; last30days solo ricerca DELIRI |

Accantonare significa lasciare fuori dalla configurazione attiva e riaprire soltanto con un'esigenza concreta, non cancellare la ricerca pregressa. Le scelte preferenziali sono condizionate a prove di qualità, portabilità, affidabilità, costo e manutenzione. Le funzioni finanziate restano integralmente da soddisfare: architettura, archivio, Core, MITL, identità, pseudonimizzazione, registro, backup, edge, remoto, onboarding, posta/PEC, calendario, termini, ingestion, fascicolo, dashboard/PWA, redazione, portale cliente, firma/PCT, offline udienza, modelli locali, RAG, ricerca giuridica, frontier, skill, agenti di controllo, UX, collaudo, consegna/garanzia, residuo di sviluppo, abbonamenti, hardware, formazione/DNSH/KPI e quadro finanziario. Il riuso non implica rinuncia alle prestazioni o modifica contrattuale automatica. Distinguere risparmio di codice da costo effettivo e da economia negoziabile.

## 12. Registro di ricezione e fonti vincolanti

| Documento | ID Drive / riferimento | Integrità / trattamento |
|---|---|---|
| [Dossier unitario v0.7](https://drive.google.com/file/d/1PBBg-mrBjt__YYm7gxH2_JN4ebRIZYtg/view) | 1PBBg-mrBjt__YYm7gxH2_JN4ebRIZYtg | 336157 byte; SHA-256 2431efc815a3590de3855f89763d6da9421eb605130887ddfb1b21ed8a4ee29c, coincidente con la copia locale; fonte integrale immutata |
| [Mandato di convergenza e piano sperimentale 01](https://drive.google.com/file/d/1aNCO8KFlTzSNScskH_RncZTi-Dyl6VfX/view) | 1aNCO8KFlTzSNScskH_RncZTi-Dyl6VfX | 12690 byte; SHA-256 Drive ca55c662fa930511596aa871b45e588274e3ccd9628931ded889ef5a12c10cb1; mandato e piano preservati, raccordati sotto |
| [DELIRI – Convergenza Antigravity](https://drive.google.com/file/d/1zPcEnRstOf0kWtMUylymxWWTDiIzrOVI/view) | 1zPcEnRstOf0kWtMUylymxWWTDiIzrOVI | 14181 byte; SHA-256 Drive 60b6f01f7b5a21d24f87f50bfa32e5f6a81095713e50791fff8a73e5f34e6a67; RECEPITO v0.8 §§1, 5–6, 8, 10–11, 13–14 |
| [DELIRI – Integrazione Google e ArtCraft](https://drive.google.com/file/d/1QtAR86o7aV6hKVYOrREqEoankw5oqZ-b/view) | 1QtAR86o7aV6hKVYOrREqEoankw5oqZ-b | 12640 byte; SHA-256 Drive aa0fbbd7df2c81bfb34c25b8b40502c21908d237fce2b5f03acd386a63ad5b0c; RECEPITO v0.8 §§1, 6–9, 11, 13–14 |
| [Protocollo permanente](https://drive.google.com/file/d/1AjHlEL-yrJmPbTABi0Qy5iVMLqrTKFiQ/view) | 1AjHlEL-yrJmPbTABi0Qy5iVMLqrTKFiQ | immutato; Drive documenti e decisioni, separato dalla coda tecnica |
| [Registro operativo CANTIERE](https://docs.google.com/document/d/1GOhP2pqBzst30OhC7b8xTw76DxX3Rx04qWlXSlgAM30/edit) | 1GOhP2pqBzst30OhC7b8xTw76DxX3Rx04qWlXSlgAM30 | letto direttamente il 7 dicembre; evidenze attribuite alla fonte, §15; nessuna modifica |
| [B1 sorgenti e prove](https://drive.google.com/file/d/1ZW6sDREHCX2rJPVhoPqzmI5MsXJqXobz/view) | 1ZW6sDREHCX2rJPVhoPqzmI5MsXJqXobz | 43568 byte; SHA-256 Drive a5f467b9ebee7f8910d3d1f45782edd79a89f8adfbbf8918dbe61039f56ace58; evidenza riferita, non riesecuzione della Direzione |
| [B1 revisione indipendente](https://drive.google.com/file/d/1j_pfwgr5cKLO-sayYotOdqPNNz5JnTA7/view) | 1j_pfwgr5cKLO-sayYotOdqPNNz5JnTA7 | 4486 byte; SHA-256 Drive 10ffe6ba2a82820c227fa4fbf12ff670a7c5a0a1b965a7c5b884938fcb17aa02; letto integralmente, §15 |
| [Ricevuta trasporto Drive](https://drive.google.com/file/d/1PHGfmNSW7IUY7j99ihySwNlVKE-EtIR6/view) | 1PHGfmNSW7IUY7j99ihySwNlVKE-EtIR6 | 860 byte; SHA-256 Drive 007932c42af3a2b917905b69df36a7b215a12c4b9c4288618226df07bf175eb4; cloud, non collegamento MiniLap |
| [Incarico A0/A1](https://drive.google.com/file/d/1OWYrLcKx-LA_a05iPyWoXIXpMXmWUfkN/view) | 1OWYrLcKx-LA_a05iPyWoXIXpMXmWUfkN | preservato; verificare revisione e allineamento topologia prima della presa in carico |

I due contributi DELIRI sono stati letti per intero tramite connettore. Gli hash sopra indicati per questi file sono metadati Drive, non hash ricalcolati sui byte scaricati. Le fonti esterne e i video citati nei delta restano raggiungibili nei documenti originali. La Direzione non ha effettuato in questa sessione un nuovo riscontro indipendente di ciascuna funzionalità esterna; non costituiscono quindi nuove evidenze operative. DELIRI non deve ritrasmettere questi stessi contributi salvo correzione motivata.

## 13. Registro delle determinazioni e raccordo delle novità

| ID | Stato | Determinazione e raccordo alla baseline |
|---|---|---|
| D08-01 | D diretta del 6 dicembre, mandato 01 | Rust/Axum/Tokio, SQLite, Python, TypeScript preferenziali; prevale sulla preferenza Python/FastAPI proposta in R03-02; variante MU02 separata |
| D08-02 | D riportata da DELIRI, 7 dicembre | Semplicità proporzionata a due soci, pari accesso al patrimonio, scope distinto per agenti; niente compartimentazioni tra soci, fermi gli obblighi applicabili |
| D08-03 | D riportata da DELIRI, 7 dicembre | MiniLap sperimentazione, NUC 16 GB server provvisorio, N100 32 GB personale fuori R32, Mac Studio definitivo e due MacBook; prevale sulla topologia anteriore |
| D08-04 | D riportata da DELIRI, 7 dicembre | Google infrastruttura operativa; neutralità cognitiva; giudizio negativo personale su Gemini 3, interesse a provare Neon; nessuna preferenza cognitiva implicita |
| D08-05 | D riportata da DELIRI, 7 dicembre | Incertezza fra Docs e WordCraft, uso corrente di ArtCraft/MailCraft; confronto editor aperto, nessuna nuova adozione in blocco |
| R08-01 | P, qualificazione | Antigravity primo candidato complessivo: Orchestrator, Sidecars, Automations, Hooks, Remote Control, Remote Agents, progetti/Knowledge Work, MCP Apps, import e /learn; riuso selettivo e verifica del lavoro evitato. Estende A.5/A.7, K04/06/07/08/11/12/14/47/51, LAB esistenti |
| R08-02 | P/C | Workspace Studio prima prova, MCP/API/CLI ufficiali ove disponibili; AI Studio prototipazione e trasferimento sorgenti. n8n/Windmill, Lovable/Bolt subordinati a lacune; A.8/K10/LAB-14 e B4, nessuna migrazione automatica |
| R08-03 | C | Orca comparatore prioritario del Control Plane se deficit multi-harness (repository riportato https://github.com/stablyai/orca), T3 riserva; Odysseus (https://github.com/odysseus-dev/odysseus) comparatore di scrivania dopo host nativi, ArtCraft e MCP Apps; non introdurre tre sistemi |
| R08-04 | P/C | WordCraft vs Docs, MailCraft client umano distinto dall'acquisizione, PdfCraft viewer/strumento PDF; eventuale SlideCraft da identificare, non previsto come dipendenza. A.8/K20/LAB-15/30–34/43 e LAB-14/18/48 |
| R08-05 | C | NotebookLM/Gemini Notebook analisi derivata e viste informative; Interactive Sites, collegamento Docs e Slides solo se effettivamente supportati. API/MCP gestione fonti distinte da query/artefatti; K49/LAB-49 invariato nelle due fasi |
| R08-06 | P | Modern Web Guidance come skill tecnica complementare al collaudo Chrome DevTools MCP; /learn e import Claude Code come ingresso al processo Skill Factory, generatore neutrale invariato; LAB-33/39/40/45 |
| X08-01 | R | Rinviare DBOS/Temporal/Restate, LangGraph, Amalia, LLMRouter e Conductor autonomo finché nativi/Core insufficienti; niente annullamento delle specifiche dei LAB né adozione di altri prodotti per aggirare un blocco |
| X08-02 | R | Gemini Tasks accantonato per limiti di disponibilità riferiti; AppFlowy/AutoClip ridondanti, video-explainer non pertinente, last30days solo ricerca DELIRI; non riproporre skill già censite |

D08-02–05 sono acquisizioni di decisioni riferite dalle trasmissioni DELIRI, non trascrizioni integrali verificate dalla Direzione. Se lo Studio corregge una formulazione, prevale la fonte diretta. R08/X08 sono proposte di convergenza e accantonamento dal percorso iniziale, non provvedimenti di disinstallazione o divieti perpetui. Nessun aggiornamento elimina un requisito, riduce la fornitura, determina spesa o assume collaudate funzionalità dichiarate dai fornitori. Il protocollo di convergenza del mandato 01 resta integralmente in vigore.

## 14. Raccordo del piano sperimentale esistente, non nuovo mandato esecutivo

La sequenza A0–A3 e B1–B6 del mandato 01 resta. I 52 LAB della v0.7 mantengono i loro ID, fixture e criteri; non sono progetti da installare tutti. Si aggiorna soltanto l'ordine preferenziale delle tecnologie e la topologia. Tutte le prove restano su materiale sintetico, salvo autorizzazioni professionali separate.

| Percorso | Raccordo al mandato 01 | Criteri nuovi o confermati |
|---|---|---|
| A0 | Inventario distinto MiniLap e NUC, N100 escluso | verificare boot, rete, risorse, accessi e disponibilità del patrimonio; nessuna installazione sul NUC implicitamente autorizzata; rispettare le pause e gli interventi fisici concordati |
| A1 | Antigravity, primo esecutore | versione CLI/app, account, quota, no extra usage, headless e diniego; Remote Control e Sidecars solo se supportati; non confondere login web e istanza raggiungibile |
| A2–A3 | LAB-03/04/05, C2–C5 | un canale canonico per ID/revisione, ricezione, esecuzione, test, revisione indipendente, correzione, ritorno e ripresa; verificare prima capacità native. GitHub preferenza da qualificare, Drive trasporto cloud già provato e possibile transitorio; non duplicare code. Orca solo se insufficienza specifica, OpenCode/Codex secondo autorizzazione effettiva. Test 24h, tre job, reboot, rete, duplicati, tardivi e quote; nessuna equivalenza fra login e autonomia |
| B1 | LAB-06/10/17/18/20 | preservare commit e prove cloud; trasferimento/test client-server su NUC/MiniLap da autorizzare e verificare; completare autenticazione, MIME/p7m, due computi dei termini, MITL, restore effettivi. Non ricostruire da zero |
| B2 | LAB-09/11/13/22/38/47/51 | Neon vs GPT/Opus con materiale, skill e incarichi identici: cronologia/prove, strategia, ricerca con fonti, redazione, revisione conservativa; single-model vs Orchestrator/nativi; errori, omissioni, citazioni, stile, quota e tempo; pianificatore/worker non basta a indipendenza. Nessun primato di Gemini; rinviare router appreso |
| B3 | LAB-14/15/30/31/34/43 | Docs e WordCraft su stesso atto, foglio/seguifoglio, note/indici/numerazione/produzioni, PDF/DOCX round-trip, cinque proposte, rifiuto/modifica/ambiguità/concorrenti, diff verificato; Plannotator vs funzioni native; un master per atto, salvaguardia Word/task pane e ID/permessi quando applicabile |
| B4 | LAB-07/12/32/33/41/42 | host nativi e MCP Apps prima della shell; inline, pannello, pagina e viewer di frame.json da verificare; AI Studio export e sorgenti indipendenti, stessa fixture cronologia/diagrammi/decisioni/mobile/HTML; Notebook Interactive Sites comparatore derivato; PPT Master vs Slides/Notebook, export modificabile e PDF offline; Odysseus solo per lacune. Modern Web Guidance skill, DevTools MCP per resa effettiva |
| B5 | LAB-14/18/24/48 | Workspace Studio trigger sintetici, smistamento proposto, errori, duplicati, scope e lavoro residuo; MailCraft storico completo e ricevute PEC, PdfCraft solo capacità pertinenti; acquisizione indipendente e WhatsApp gateway; no nuovi numeri o caselle reali |
| B6 | LAB-19/20/21/23/25/26/35/36/37/49 | inferenza Apple al momento della disponibilità, benchmark documentale locale e NotebookLM gestione fonti/query distinte; NUC non equivalente ad Apple Silicon; nessun nuovo stack o hardware preventivo |
| Skill Factory | LAB-39/40/45/50 e LAB-09/43 | /learn e import Claude Code verificare diff, compatibilità, sincronizzazione e fonte unica Brain, nessuna promozione autonoma; CLI-Anything solo adattatori mancanti, audit e rollback; /goal, /grill-me, /compact, /btw e plugin store non modificano mandato o permessi |

Le 35 aree della matrice v0.7, i gate economici/contrattuali e le originarie specifiche dei LAB conservano ogni dettaglio. In particolare non si modifica il perimetro Matteini, il corrispettivo o le condizioni Unioncamere; non si assume risparmio da semplice presenza di componenti esistenti. Raccordi essenziali: 01–10 Core, autorità, accessi, backup e topologia; 11–21 ingressi, anagrafica, agenda, termini, Frame, redazione, PWA, portale, eSAW/PCT e offline; 22–28 modelli, RAG, ricerca, frontier, skill, organico e UX; 29–35 collaudo, garanzia, WBS, abbonamenti, hardware, formazione e quadro economico. Nessuna area rimossa.

## 15. Stato delle evidenze, separato dall'architettura

B1: commit 2bb0debee4e78056984f1644150531aa94763f52. Revisione indipendente letta direttamente: 24/24 controlli HTTP e SQLite su clone Linux cloud, fallimento atteso disabilitando il controllo versione, ripristino del sorgente e nuova riuscita 24/24. Hash e immutabilità dei documenti fittizi, deduplica, locator, proposte, rifiuto di stale version, approvazione concorrente, integrità SQLite e restore da copia. Il riavvio è del processo dopo commit, non del dispositivo durante scrittura. Ruoli e identità simulati, nessuna autenticazione di produzione. Non equivale a LAB-17 completo, C4/C5 o collaudo sul MiniLap/NUC. La Direzione ha letto il rapporto e verificato i metadati del pacchetto, non rieseguito i test.

Trasporto: il Director ha documentato la ricevuta cloud↔Drive dell'incarico A0/A1 r1 e il relativo ritorno senza inoltro umano. Non è stata ricevuta presa in carico sul MiniLap. Antigravity CLI 1.5.25 installata manualmente sul MiniLap secondo registro e fotografia verificata dal Director; OAuth CLI non completato, Remote Control web autenticato ma nessuna istanza collegata. Non si presume funzionante l'esecuzione locale. C1–C5 aperti.

Il registro operativo segnala la pausa in attesa della chiavetta USB, la richiesta di sostituire Mint, Ubuntu candidato e successiva prova Proxmox accettata in Cantiere, con Wi-Fi obbligatorio e verifica del pannello dopo riavvio; nessuna nuova installazione attestata. Debian netinst come eventuale percorso se necessario, non nuova scelta definitiva. La rettifica hardware DELIRI distingue NUC da N100; nessuna presa in carico o inventario NUC attestata e nessun via libera implicito a modificarlo. Il nuovo assetto client-server va qualificato senza annullare il lavoro B1. Il precedente runner Windows non prova lo stato attuale.

La Direzione non ha modificato dispositivi, account, coda o configurazioni; nessun nuovo acquisto, test esterno, installazione o incarico esecutivo automatico. Gli eventuali nuovi rapporti sono acquisiti secondo il protocollo permanente, con evidenze e limiti. La presente versione non è una certificazione di prodotto o autonomia.
