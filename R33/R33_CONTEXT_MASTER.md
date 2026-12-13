---
title: R33 – Resilient Professional Environment
as_of: 2026-12-14
status: Specifica vigente e repertorio tecnico
---

# R33 – Resilient Professional Environment

Ambiente professionale ibrido, multimodello e a sostituibilità permanente per PCR Legal. Obiettivo: qualità forense, produttività, continuità e sostenibilità. Il presente documento descrive il progetto attuale: requisiti vincolanti, componenti candidate, evidenze tecniche e decisioni negative motivate. Architecture specifica i contratti e le alternative; Current State contiene lo stato operativo e i collaudi. Nessun candidato è approvato solo perché censito.


## 1. Principi e obiettivi

La Direzione riesamina l’intera architettura a partire dalle attività dei due avvocati, dai vincoli del progetto e dalle evidenze disponibili. A ogni nuova acquisizione rilegge le specifiche, lo stato delle prove e i documenti interessati. Ricostruisce anzitutto la soluzione che sceglierebbe oggi se nessun componente fosse già installato. Confronta poi questa soluzione con quella in uso, tenendo conto del lavoro riutilizzabile, dei costi di passaggio, della reversibilità e delle funzioni che andrebbero perdute.

L’Architettura espone una sola proposta di riferimento e distingue le alternative ancora da provare. Il Master conserva i requisiti e il repertorio tecnico. Lo Stato corrente documenta i risultati riproducibili e le lacune aperte. Le scelte valgono in tutte le sezioni che ne dipendono. Una novità può cambiare anche i confini fra le funzioni. La stabilità dell’architettura tutela la continuità del lavoro professionale e la sostituibilità delle implementazioni.

La numerazione M01–M66 identifica le disposizioni per materia. Per il patrimonio professionale fa fede Drive. Per i tre documenti progettuali fa fede il ramo r33/documentation. Gli indici sono rigenerabili. Il server conserva lo stato operativo indispensabile alla prosecuzione del lavoro. La priorità del § M39 riguarda le richieste dell’avvocato, non le letture autonome degli specialisti.

R33 si articola in sei livelli funzionali. L’infrastruttura rende persistente e accessibile il lavoro (§§3 e 7). Il Company Brain custodisce identità e metodo (§4). L’autonomia operativa segue gli eventi e assicura la ripresa (§2 e M53). L’organico cognitivo svolge e verifica l’incarico (§§4–6). L’ambiente professionale presenta originali, proposte e pendenze (§§9–10). L’evoluzione permanente qualifica le modifiche (§§11–12). I vincoli di accesso, riservatezza, costo e finanziamento si applicano trasversalmente (§§8 e 13).

Il ciclo operativo trasforma un evento in conseguenze individuabili. Il ciclo cognitivo professionale riceve una richiesta o un incarico preparatorio, ne riconosce l’origine e restituisce un elaborato verificabile. Il ciclo evolutivo ricava da un difetto una prova riproducibile, separata dai dati della pratica. Condividono le definizioni delle risorse e i contratti di lavoro. Nessuno dei tre richiede per principio un proprio runtime.

La qualità professionale è sempre al primissimo posto, inderogabile. Correttezza giuridica, esistenza e pertinenza delle fonti, completezza, profondità, precisione, fedeltà alle istruzioni e integrità documentale sono requisiti di ammissibilità. Riservatezza, affidabilità e continuità non possono essere sacrificate. Velocità, costi, consumi e quote devono essere ottimizzati soltanto fra configurazioni professionalmente idonee. Il risparmio non compensa un errore critico. Non degradare silenziosamente la qualità in caso di esaurimento delle quote; segnalare l'insufficienza e ricorrere a esecutore qualificato o all'avvocato, senza spesa autonoma. Applicare il principio a Google-first, esecutori locali, acquisizioni, skill, router e sperimentazioni. Non imporre riscritture né accorciamenti dei testi approvati. Nessuna promozione di modifiche sperimentali sulla sola base del punteggio aggregato.

Quality-first, deterministic coordination, hybrid cognition, subscription-aware, runtime-agnostic. Google può rimanere stabilmente ambiente principale ove qualificato. Avviare Workspace e Company Brain immediatamente, in parallelo con acquisizioni e G0. Nessuna fase obbligatoria di dismissione. Antigravity primo candidato operativo, non vincolo. Sette responsabilità funzionali: Agent, Task, Context, Memory, Workspace, Model Router, Policy. Un solo coordinatore operativo deterministico, richiesta originale simultaneamente disponibile allo specialista esecutore, al Case Assistant, allo Skill Assistant e al Compliance Sentinel e pianificazione articolata solo quando occorre. Il Company Brain è indipendente dai runtime. La scrivania, Archive/Workspace, il futuro Frame e i motori documentali svolgono responsabilità distinte. Scegliere il minimo sviluppo originale necessario.

La responsabilità professionale rimane all’avvocato. L’harness preserva l’indipendenza dell’organizzazione del lavoro, anche quando delega l'esecuzione a servizi esterni. Non deve replicare integralmente ChatGPT, Claude, Antigravity o un ambiente generalista. Interfaccia stabile e specializzata; niente menu per immagini, siti o funzioni estranee alla professione salvo utilità concreta. Funzioni iniziali: progetto permanente per pratica; conversazioni persistenti e ricercabili; cambio modello senza copia-incolla; secondo parere; risorse documentali; incarichi persistenti; organico specialistico; Company Brain utilizzabile; accesso dalle due postazioni. Il lavoro già svolto in Google non deve andare perduto quando vengono introdotte componenti proprietarie.

Quattro modalità operative: conversazione libera senza grafo; incarico specialistico con ruolo e contratto minimo; procedura strutturata con grafo, revisione e intervento umano dove necessario; attività deterministica L0. Il router può suggerire l'escalation contestuale o procedurale, senza imporre burocrazia alle attività esplorative. Non convocare l'intero organico per ogni operazione. Preservare indipendenza delle verifiche critiche, limitare chiamate superflue e scegliere l'esecutore appropriato. Per la ripresa conservare incarico, elaborati, fonti, questioni irrisolte e stato utile, non pretendere accesso al ragionamento interno non esposto dal modello.

### M06. Configurazione iniziale

Concentrare la prima fase di R33 sulle funzionalità cognitive, utilizzando prevalentemente modelli frontier cloud e i servizi già disponibili nell'ecosistema Google Workspace.

Preservare la distinzione fra:

- configurazione iniziale immediatamente utilizzabile;
- architettura evolutiva di R33;
- capacità aggiuntive da introdurre soltanto quando ne sia dimostrata l'utilità.

La configurazione iniziale non deve essere inutilmente appesantita, ma nemmeno trasformata nel limite definitivo delle ambizioni progettuali.

### M66. Vincoli conclusivi

Preservare integralmente le parti della documentazione vigente non interessate dalle nuove direttive.

Non assumere impegni economici senza autorizzazione.

Non modificare direttamente il ramo principale del repository.

Non utilizzare dati professionali reali negli ambienti di sviluppo non qualificati.

Non introdurre sistemi proprietari di gestione delle autorizzazioni o registri generalizzati delle decisioni degli avvocati.

Non trasformare la ricognizione tecnologica in una successione di revisioni architetturali determinate dall'ultima scoperta.

Non dichiarare superato un candidato in assenza di ragioni documentate.

L'obiettivo rimane la realizzazione di un ambiente professionale cognitivamente autonomo, portabile, interoperabile, economicamente sostenibile e capace di assicurare la massima qualità del lavoro giuridico.

La direzione deve acquisire quanto più possibile da implementazioni esistenti, sviluppare soltanto ciò che effettivamente manca e proporre un'architettura coerente con le concrete modalità di lavoro dello Studio.

## 2. Coordinamento, runtime e interoperabilità

La configurazione preferenziale è l’ibrida D del documento Architecture. La scelta tra coordinatori tecnici resta distinta dalla scelta della configurazione. Lo specialista incaricato elabora la risposta. Il Case Assistant cura la continuità informativa, lo Skill Assistant predispone gli strumenti, il Compliance Sentinel richiama i vincoli, il Case Director la direzione professionale della pratica, il coordinatore tecnico l’esecuzione affidabile. La gestione del contesto non richiede un secondo orchestratore.

#### Autonomia a scrivania chiusa

Applicare la sequenza OODA alla ricezione di PEC, documenti, comunicazioni e variazioni di agenda. L’evento di ingresso identifica l’origine. L’osservazione distingue ciò che il sistema ha ricevuto da ciò che una parte sostiene. La disposizione operativa (Disposition) seleziona una o più conseguenze. L’esecuzione produce un risultato controllabile anche dall’altra postazione.

| Esigenza | Conseguenza ammessa | Limite |
|---|---|---|
| Acquisizione di un allegato | Conservare l’originale, identificarne la versione e proporre la relazione con la pratica | Con identificazione incerta sospendere l’associazione e lasciare disponibile la comunicazione |
| Rettifica di una fonte | Individuare i passi dipendenti e predisporre un confronto | Una dichiarazione contraria rimane distinguibile da una rettifica documentata |
| Nuova questione | Attivare lo specialista pertinente o una Professional Factory | L’evento automatico conserva la sua provenienza. Non vale come istruzione dell’avvocato |
| Effetto su atto, termine o destinatario | Portare all’avvocato la proposta e la prova che la giustifica | Nessun invio, deposito o cambiamento definitivo per anticipazione |
| Possibile conoscenza riusabile | Isolare una proposta per la Skill Factory o il curatore del Brain | Nessun trasferimento automatico dalla singola pratica alle regole generali |

Una sola pendenza può riunire più conseguenze dello stesso evento. Una risposta tardiva riferita alla bozza superata perde efficacia sulla bozza corrente. La fonte originaria resta consultabile. Rilevare timer, duplicati e terminazione delle attività senza ricorrere a inferenza continua.

Antigravity SDK: https://github.com/google-antigravity/antigravity-sdk-python ; types.py blob 64d9204e6a7879d7bbe4fca8a84c734d1f494b83 esaminato: SubagentConfig, InlineSkill, ereditarietà/override skill, CapabilitiesConfig, CompactionConfig, BudgetConfig, UsageMetadata, Step, WorkflowProgress, ToolCall/Result, HookResult, SessionContinuationMode. LocalOpenAIAgentConfig e LiteRTAgentConfig documentati; test parità cloud/locale, endpoint dei subagent, schema, strumenti, concorrenza. SDK aperto Apache 2.0, runtime proprietario. ACP sessioni non automaticamente interscambiabili con desktop/IDE. Fonti https://antigravity.google/docs/sdk/ ; https://antigravity.google/terms ; https://antigravity.google/docs/dynamic-workflows/ ; https://antigravity.google/docs/sdk/local-models/ ; https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools/connect-enterprise-gateway . Goal/Swarm/Teamwork/Learn/hooks/MCP Apps candidati, non equivalenza durevole dimostrata.

Hybrid Orchestrator https://github.com/google-gemma/cookbook/tree/main/apps/antigravity-hybrid-orchestrator ; hybrid_orchestrator.py blob cc60c28c0335ea50c7bdeed857dfa8dbcb370dc3: extract_public_skeleton, plan_with_gemini, Swarm.build/critique/test/run_lane. Planner riceve scheletro AST, worker locali, due candidati, confronto cieco, verifica e rollback. Lock serializza turni, stessa istanza locale, clear_history, JSON regex, fallback arbitrario prima alternativa se verdetto malformato, token stimati; checkpoint.py blob 2f47d2bec9a62ee05ee0a0b4a930284b9c3c0ccf riguarda pesi modello non incarichi. 97,2% token locali dichiarati in demo informatica, non trasferibili. Correggere fallimenti, completezza piano, risultati tipizzati e indipendenza revisori; non adottare demo come kernel durevole.

Strands AI Functions https://github.com/strands-labs/ai-functions ; pyproject blob b1dc6060eb48357858d98fc4ed4d755225aec758 Apache 2.0, Alpha, Python >=3.12; docs/architecture.md blob 4b7485cf039331cbd4e6ee75692aebcf09d10c9c: Spawnable, Thread, AIThread, Coordinator, Worker, ThreadHandle, Event, ThreadContext, post-condizioni, peer discovery, list_threads/send_message MCP; wrapper Claude Code, Codex, Kiro dichiarati. InMemoryCoordinator non dimostra durata a riavvio; log eventi ricostruisce storia, valutare minimizzazione e persistenza. Antigravity adapter da provare, non nativo accertato. Strands Harness SDK https://github.com/strands-agents/harness-sdk Rust developer preview; confronto con SDK Google, non duplicare loop. AWS Quick https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/ : coordinatore deterministico, thread, eventi e worker indipendenti, non presupporre codice prodotto disponibile.

Orkestra https://github.com/andyyaro/orkestra ; pyproject blob 8c0b4658a79ffa17d7047273211793f375d38c09 v0.5.5 Beta Apache 2.0 Python >=3.12, Pydantic/Typer/Rich/Tomlkit, test live opzionali; director/kernel, SQLite, adapter CLI, rate limits, revisione e idempotenza dichiarati; kernel non ancora letto (percorsi 404), separare worktree e logica coding. Distinto https://github.com/burakdemir16/Orkestra-CLI : fallback, quota, steering, stato; da ispezionare. LangGraph https://github.com/langchain-ai/langgraph : grafi, checkpoint, interrupt, ripresa; verificare semantica effetti esterni. Altri candidati ADK, OpenAI Agents SDK, Microsoft Agent Framework, CrewAI, Strands SDK, OpenCode, Pi, Basis, Octos; scegliere solo primitive distintive.

PyModel https://github.com/PyModel/antigravity-mcp ; package.json blob d0b2e8e1a8c7a2ffe8ed679b933156ec425c1c0f v2.11.0 MIT Node>=20 MCP/Zod; src/index.ts blob a5f3d69ff87652b7adbb17c924acf3d0e47b04eb stdio, chiusura pipe arresta figli gestiti. Test agy-contract dichiarato; CLI autenticata ufficiale, agy>=1.5.22 raccomandato per quote. Provare resume, cancel, disconnessione, quota, exact model, nessun fallback non qualificato. ACP per sessione interattiva; MCP per delega circoscritta; CLI headless per task tipizzato; SDK per workflow. AGY MCP https://github.com/sandraschi/agy-mcp gestione skill/config/lockfile, da ispezionare. ACP wrapper jiridanek/agy-acp, shubzkothekar/antigravity-acp, sibbl/google-antigravity-acp, openclaw/acpx, pingdotgg/t3code candidati.

Quattro configurazioni in competizione: SDK Antigravity dominante; Strands AI Functions dominante; kernel derivato da Orkestra; LangGraph con deleghe. Non sovrapporre. Contratti comuni executor e task in Architecture.

Nucleo deterministico modulare, con SQLite/WAL ove appropriato, interfacce tipizzate, REST/SSE quando utili e catalogo delle azioni comune a UI, CLI, MCP e agenti. `r33d` Rust resta candidato per primitive documentali e integrative, non vincolo per il coordinatore. L'interfaccia Apple può combinare MCP Apps, HTML e SwiftUI/AppKit secondo il collaudo. Evitare infrastruttura distribuita non necessaria, duplicazione dei database, event sourcing obbligatorio e complessità di amministrazione. Separare operazioni interne transazionali dagli effetti esterni. Outbox/IntentLedger per idempotenza, lease/fencing, esito incerto e riconciliazione, soltanto nella misura necessaria alle operazioni reali. Un worker scaduto non deve poter mutare stato, neppure prima del subentro di altro worker; acquisizione e completion atomiche con stato, proprietario, token e tempo verificati; nessuna ripetizione cieca degli effetti esterni. Qualificare primitive esistenti prima di riscriverle.

Il MITL è il controllo dell'avvocato per operazioni professionali rilevanti: invii PEC, depositi, firma, scadenze e modifiche a testi già approvati secondo il mandato. Bozze, ricerche, analisi e proposte possono essere autonome; l'applicazione di una patch approvata è deterministica e vincolata al preciso contenuto e alla revisione. Non riscrivere automaticamente un testo approvato, non reinserire proposte rifiutate. Non imporre approvazioni per ogni operazione interna. Il titolare ha escluso espressamente due requisiti di prodotto: gestione amministrativa delle autorizzazioni e conservazione sistematica della storia delle decisioni degli avvocati. Non reintrodurli con altri nomi. Restano necessari isolamento fra pratiche, protezione dei dati, prevenzione di operazioni indebite e conservazione dello stato utile al lavoro degli agenti.

### M14. Runtime candidati

Consolidare la ricognizione relativa a:

- Restate;
- Rig;
- RMCP;
- ZeroClaw;
- IronClaw;
- Kameo;
- Ractor;
- Apalis;
- AutoAgents;
- Oasis;
- OpenFang;
- Golem;
- Obelisk;
- Temporal;
- BuckyOS e OpenDAN;
- Paperclip;
- GigaOS;
- ulteriori runtime già esaminati.

Distinguere fra librerie componibili, harness completi, runtime agentici, motori di esecuzione durevole, orchestratori e piattaforme applicative.

Non trattare tecnologie appartenenti a livelli differenti come se fossero automaticamente intercambiabili.

#### Confronto funzionale fra esecutori e orchestratori

Il confronto riguarda la sostituibilità delle singole funzioni, anche quando il prodotto propone una piattaforma completa. I nomi di metodi, eventi e componenti ricavati dalle ricognizioni identificano oggetti da verificare sulla specifica versione.

| Esigenza R33 | Cosa cercare nell’ecosistema Antigravity | Alternativa o residuo |
|---|---|---|
| Ricezione, assegnazione e dialogo | SDK Python, configurazione dell’agente, risposta strutturata, esecuzione non interattiva, flusso di eventi | Uno specialista deve ricevere l’input integrale anche se cambia il programma che lo esegue. Confrontare Strands, Google ADK e invocazione diretta |
| Esecuzione locale o remota | Separare configurazione del modello, connessione locale, trasporto e servizio di inferenza | Una CLI locale non rende locale il trattamento. Verificare connessioni, destinazioni e dati trasmessi per ogni modalità |
| Sessioni | Apertura, caricamento, ripresa, aggiornamenti, cancellazione e richieste di conferma via ACP dove implementate | Un ID di sessione serve al medesimo esecutore. Per uscire dal servizio occorrono documenti e stato portabile |
| Strumenti ed eventi | HookRunner, ToolRunner, TriggerRunner, strumenti caricati su richiesta, MCP e notifiche | Se mancano eventi utili, raccordare il singolo passaggio nel nucleo. Non ricostruire un secondo ambiente di interazione |
| Cooperazione | Specialisti, delega, esecuzioni concorrenti, ambienti isolati e artefatti | Confrontare coordinamento Strands AI Functions, Orkestra e grafi con sospensione LangGraph. Controllare che la revisione riceva il testo completo |
| Istruzioni e memoria | Regole di progetto, skill, continuità nativa, Antigravity Mem, Claude Mem | Maestro come possibile generatore. ICM come orientamento. OpenViking per la selezione. Nessuna memoria privata come unica fonte |
| Interfaccia | Conversazione, piani, commenti, anteprime, allegati, cronologia operativa e viste degli agenti | Confrontare MCP Apps, applicazioni native e viste estraibili. L’avvocato deve poter vedere il documento e lavorarvi senza passaggi manuali fra assistenti |
| Economia | Separare accesso interattivo, CLI, SDK, collegamento MCP e gateway | Una prova riuscita su un canale non qualifica gli altri. Misurare modello effettivo, quota, costo e condizioni G0 per ciascuna combinazione |

L’esempio Hybrid Gauntlet suggerisce di affidare la preparazione a un modello e verifiche circoscritte ad altri. Per trasferirlo al lavoro professionale occorre qualificare la parallelizzazione effettiva, l’isolamento dei giudizi e il comportamento davanti a una risposta malformata. Un responso illeggibile richiede astensione o nuova verifica, mai scelta tacita della prima alternativa. Il percorso locale confronta LiteRTAgentConfig e LocalOpenAIAgentConfig, ove presenti, con endpoint locali compatibili, MLX, Ollama e llama.cpp. Verificare parità degli strumenti, streaming, annullamento, contesto e dati effettivamente usciti dal nodo.

### M15. Ripresa locale e confronto con Restate

Confrontare prima la ripresa nativa e il minimo stato locale. Ripetere la stessa interruzione con Hermes, First Mate per le sole funzioni di delega e supervisione pertinenti, Durare, Restate e [Temporal](https://docs.temporal.io/). Per quest’ultimo confrontare Signal per una sopravvenienza, Query per la sola osservazione, Update per una richiesta con esito, Durable Timer per l’attesa e Continue-As-New per proseguire una lavorazione lunga. Verificare anche la consegna di un evento a cavallo della ripresa. Escludere la ripetizione cieca dell’effetto remoto. Se le primitive native coprono attesa, risveglio, arresto e riconciliazione, evitare il costo permanente di un servizio dedicato.

Il riferimento misurato è [Durare con SQLite](https://github.com/avvpignata-git/R32-Cantiere/blob/c31c2a85addb1ada19ed6a746cdcf8fa8d8966e2/discovery/evidence/2026-12-13/restate-durare/REPORT.md), revisione del donatore a8b3af709f1c9921871f986de4328f1ad5bb715f. Le nove prove R33, ripetute alla riapertura, coprono fra l’altro la revisione obsoleta e il passo già registrato. Il confronto con Restate riguarda il subentro concorrente e l’interruzione fra effetto e registrazione. Il riscontro del destinatario resta necessario qualunque sia il motore.

Approfondire in particolare:

- Virtual Objects;
- workflow;
- journal;
- ripresa dopo interruzioni;
- timer durevoli;
- sospensione e riattivazione;
- awakeables;
- persistenza dello stato;
- concorrenza degli incarichi;
- idempotenza delle operazioni;
- SDK Rust.

Verificare le effettive garanzie di esecuzione relativamente agli effetti prodotti su sistemi esterni.

Non presumere che il journal o il replay rendano automaticamente idempotenti tutte le operazioni esterne.

Confrontare la ripresa al singolo passo con la ripresa dell'intera sessione offerta dagli harness esistenti.

Qualificare puntualmente la licenza BUSL applicabile al server e le condizioni MIT degli SDK.

### M16. Rig e primitive agentiche Rust

Il [riscontro su Rig](https://github.com/avvpignata-git/R32-Cantiere/blob/31c91af4910f4ecc5a17a5ee7b9c16660a9060a8/discovery/evidence/2026-12-13/rig/REPORT.md) circoscrive l’utilità immediata alla riproduzione di chiamate sintetiche in laboratorio. L’impiego nel nucleo presuppone una lacuna degli adattatori esistenti, riprodotta sullo stesso incarico.

Qualificare Rig come possibile libreria per:

- collegamento dei provider;
- composizione degli agenti;
- invocazione degli strumenti;
- gestione delle sessioni;
- integrazione MCP;
- adattamento dei contesti;
- delegazione agli esecutori esterni.

Verificare direttamente l'esistenza, la maturità e le prestazioni delle singole crate e dei bridge indicati nelle consultazioni.

Non assumere la necessità di costruire un nuovo harness se le relative funzioni possono essere acquisite da esecutori esistenti.

#### Confini fra libreria, persistenza e servizio

Rig è candidato per adattatori, invocazione tipizzata e riproduzione di chiamate sintetiche. Verificare le indicazioni su rig-cassette e rig-bridge prima di dipenderne. Una riproduzione registrata misura il comportamento dell’adattatore, non il canale commerciale. RMCP riguarda il collegamento agli strumenti. Kameo e Ractor riguardano il modello ad attori. Apalis può essere valutato per lavori in coda. Non installare tutti questi meccanismi per gestire lo stesso incarico.

Per la durata confrontare ripresa di sessione, stato SQLite e Durare, un singolo servizio Restate e, quando giustificato, Temporal, Golem o Obelisk. Distinguere ripresa del dialogo, ripresa del passo e riconciliazione di un effetto remoto. Se manca conferma dopo una scrittura, rileggere il destinatario e identificare il risultato prima di ritentare. Un journal locale non certifica l’esito remoto. Verificare per ogni soluzione il carico di gestione e la licenza del server distinta da quella del client.

### M17. BuckyOS, OpenDAN e GigaOS

Esaminare BuckyOS e OpenDAN soprattutto come donatori di:

- identità agentiche;
- sessioni;
- delegazione;
- routing;
- memoria;
- cicli comportamentali;
- messaggistica;
- attivazione degli agenti;
- workflow.

Verificare l'estraibilità delle singole componenti Rust dall'ecosistema complessivo e gli obblighi derivanti dalle relative licenze.

Lo stato beta della piattaforma può sconsigliarne l'adozione integrale, ma non costituisce una ragione sufficiente per escludere l'esame delle sue componenti.

Quanto a GigaOS, le consultazioni hanno fornito risultanze divergenti sulla disponibilità del repository. L'ultimo rapporto indica un progetto prevalentemente documentale, privo di licenza esplicita e con codice estremamente limitato.

Qualificarlo pertanto, allo stato, come possibile riferimento concettuale, non come sorgente di codice acquisibile.

### M18. AgentsOS e ChittiOS

Mantenere distinti:

- interesse scientifico e concettuale;
- acquisibilità giuridica del codice;
- possibilità di estrazione delle primitive;
- maturità produttiva del sistema operativo.

Studiare in particolare:

- separazione fra identità permanente e istanza esecutiva;
- agenti dormienti;
- attivazione dinamica;
- condivisione dei prefissi contestuali;
- separazione fra cognizione ed esecuzione deterministica;
- gestione delle risorse agentiche.

Non adottare necessariamente un kernel sperimentale per acquisirne i principi architetturali.

In assenza di una licenza che consenta il riuso, limitarsi allo studio concettuale senza acquisizione del codice.

### M20. Freehand

Approfondire il progetto Microsoft Freehand e le relative implementazioni o derivazioni.

L'acquisizione di maggiore interesse riguarda il principio secondo cui i modelli frontier più capaci possono ottenere risultati migliori con un harness minimale, pochi strumenti ben progettati e un'elevata autonomia nella gestione delle risorse.

Qualificare:

- prompt minimale;
- strumenti elementari e componibili;
- gestione attiva della memoria di lavoro;
- navigazione diretta dei file;
- estrazione selettiva dei contenuti;
- osservabilità dei token e dei costi;
- riduzione delle compattazioni automatiche;
- compatibilità con ACP;
- possibilità di delegazione attraverso harness esistenti.

Verificare sperimentalmente i risultati dichiarati nei benchmark.

Non presumere che le prestazioni rilevate in attività di programmazione o analisi documentale siano automaticamente riproducibili nelle elaborazioni forensi di R33.

Valutare inoltre i port Rust emergenti, senza attribuire loro maturità in assenza di compilazioni e collaudi.

### M21. Harness adattivi

Non imporre il medesimo grado di strutturazione a tutti i modelli.

Considerare:

- harness minimale per modelli frontier capaci di organizzare autonomamente il lavoro;
- maggiore strutturazione per modelli meno capaci;
- strumenti deterministici per le operazioni che richiedono risultati esatti;
- procedure professionali vincolanti indipendenti dal modello utilizzato.

L'architettura deve favorire l'autonomia cognitiva senza rinunciare al rigore dell'esecuzione.

#### Che cosa delegare al modello

Il principio FreeHand riguarda la libertà di decidere il percorso di ricerca e la gestione dei propri appunti. Il modello vede il margine residuo di tempo, costo e contesto, può riorganizzare gli appunti ed espungere digressioni. Questa libertà non si estende alle istruzioni originali, alle fonti, ai testi protetti o alle risultanze contrarie. La disponibilità di una shell generica nella dimostrazione non implica che essa debba essere lo strumento professionale dello Studio.

Qualificare separatamente autonomia, istruzioni minime e procedure esplicite a parità di modello. Nei passaggi ricorrenti o delicati una procedura verificabile può essere preferibile. Nei passaggi esplorativi evitare sequenze che costringano il modello ad acquisire risorse irrilevanti. I port indicati come FreehandR e freehand-rs rimangono segnalazioni da identificare e verificare. Nessuna equivalenza acquisita con l’implementazione di riferimento.

### M22. Delegazione agli esecutori esistenti

#### Coordinamento per eventi e distribuzione dei ruoli

[firstmate](https://github.com/kunchenguid/firstmate/tree/35a1b8e68b0e4d5312f5eaac715d49a4ce7721d2) tratta l’identità come una directory portabile di istruzioni, skill, strumenti e convenzioni. Il contratto di supervisione rimane separato dall’esecutore. Si distinguono l’indagine che restituisce elementi verificabili e la produzione che consegna un elaborato. Lo stato su disco identifica incarico, tentativo e risultato atteso. In bin/fm-watch.sh e bin/fm-classify-lib.sh sono separabili il risveglio, la classificazione dell’evento e il richiamo del coordinatore. La complessità delle dipendenze di shell e delle sessioni suggerisce di provare prima il metodo con gli eventi già prodotti dall’esecutore.

Nel Cantiere confrontare il supervisore First Mate e i suoi coordinatori secondari remoti con la gestione nativa di gruppi in Antigravity. Ciascun coordinatore secondario deve avere uno spazio proprio e un solo responsabile dell’esito finale. [treehouse](https://github.com/kunchenguid/treehouse/tree/eded292257cdebbf2f26a7ff6a45526277d38653) separa alberi di lavoro Git, senza fornire isolamento di sicurezza. [no-mistakes](https://github.com/kunchenguid/no-mistakes/tree/753a0f60df97b01218b45e3bbac7c0c1418b3165) offre una sequenza di revisione e prove da utilizzare escludendo pubblicazione e riparazioni automatiche sul ramo principale. [tasks-axi](https://github.com/kunchenguid/tasks-axi/tree/9401ff899c0d1d8ae6b4fd8727b9025abda2032c) suggerisce variazioni circoscritte dell’incarico su supporti diversi. [lavish-axi](https://github.com/kunchenguid/lavish-axi/tree/952b80866d6076773667e1b2ff2abe22eb79fd97) suggerisce l’ispezione e la modifica di elaborati HTML. Non imporre né Git né HTML agli atti dello Studio.

In R33 operativo la distribuzione portabile deriva dal Company Brain e contiene i riferimenti alle risorse approvate. Una ricerca si chiude con fonti, lacune e obiezioni. Una produzione richiede inoltre documento effettivamente accessibile, revisione e controllo delle parti protette. Attese, timer, eventi ripetuti e rilevamento della consegna competono a funzioni deterministiche. Lo specialista interpreta il risultato e stabilisce se occorre altro lavoro. Un evento di completamento tecnico non attesta la sufficienza della prestazione.

Preferire eventi nativi. Se mancano, usare un osservatore locale per le transizioni e uno scheduler per le scadenze. Al riavvio controllare i lavori aperti anche se la notifica è andata perduta. First Mate è il confronto per la delega, Paperclip per assegnazioni concorrenti, Hermes per la presentazione delle pendenze e Restate per la ripresa durevole. Ogni funzione che il canale offre già riduce lo sviluppo residuo. Evitare interrogazioni periodiche affidate a un modello.

Qualificare la possibilità di utilizzare come esecutori:

- Claude Code;
- Codex;
- Antigravity;
- Gemini CLI;
- OpenCode;
- OpenCodeGo;
- altri harness ufficiali o compatibili.

Studiare i protocolli ACP, MCP e le interfacce ufficiali pertinenti.

Distinguere fra accesso agli strumenti, delegazione a un agente, invocazione di un harness e gestione della sessione.

Non sviluppare protocolli proprietari quando le medesime funzioni siano adeguatamente coperte da standard esistenti.

#### Accesso diretto, adattatori e differenze fra progetti omonimi

Una prova di CLI non interattiva deve distinguere eventi NDJSON su ingresso e uscita standard, errori, esito finale, ripresa dopo interruzione e processi figli. Per ACP registrare il supporto effettivo di session/new, session/load, session/resume, session/update e session/request_permission. Non presupporre che ogni metodo sia disponibile su ogni esecutore. Per MCP verificare se si espone uno strumento o si delega un incarico completo. A2A è pertinente solo quando due agenti autonomi debbano scambiarsi incarichi e risultati.

Distinguere andyyaro/orkestra, da esaminare per il coordinamento, da burakdemir16/Orkestra-CLI, candidato per la scrivania e i collegamenti alle CLI. Tenere separati HengWeiBin/oh-my-antigravity, TurnaboutHero/oh-my-antigravity, Joonghyun-Lee-Frieren/oh-my-antigravity e le famiglie oh-my-ag. Verificare per ciascuna identità, regole, delega, installazione selettiva e portabilità oltre il dominio della programmazione. Il nome comune non prova la discendenza del codice.

Confrontare PyModel, AGY MCP, acpx e i ponti ACP con l’accesso diretto. Scartare il ponte se duplica l’interfaccia senza aggiungere una capacità utile o se altera l’identità del servizio. Studiare Pi per la granularità del ciclo, Hermes per procedure e competenze, OpenHarness ed ECC per estensioni, OpenCode per la gestione delle sessioni, DeepSeek Harness, Basis e Octos per componenti isolabili. Restano nel confronto TinyAgents, ECMWF Multi-Agents, t3code e gli altri riferimenti del repertorio.

### M23. Paperclip

Approfondire Paperclip quale possibile piano di coordinamento dell'organico agentico.

Verificare direttamente:

- adattatori verso gli esecutori esistenti;
- assegnazione degli incarichi;
- delegazione;
- sessioni persistenti;
- heartbeat;
- risvegli programmati;
- ripresa dopo interruzione;
- coordinamento di specialisti;
- distinzione fra identità, incarico e sessione.

Particolare attenzione deve essere riservata alla possibilità di invocare CLI ufficiali e riprendere le relative sessioni.

Non introdurre automaticamente tutte le funzionalità organizzative e gestionali di Paperclip.

Confrontarne le capacità con Restate e con gli strumenti nativi degli harness, considerando che la ripresa di una sessione non equivale necessariamente alla ripresa durevole di un singolo passo operativo.

#### Responsabilità organizzative

Un avvio periodico, un agente che riprende un incarico sospeso e un processo che riparte dal passo interrotto rispondono a esigenze diverse. Paperclip è candidato per assegnazioni, risvegli e passaggio di consegne. Il motore durevole è candidato per l’esecuzione affidabile di un singolo incarico. Se il programma in uso soddisfa già entrambi i bisogni, eliminare il livello sovrapposto. Non riprodurre organigrammi amministrativi, centri di costo o sistemi autorizzativi estranei alla pratica professionale.

### M60. Configurazioni alternative

Elaborare almeno quattro configurazioni:

A. Configurazione minimale, prevalentemente Google-first e fondata sugli harness esistenti.

B. Configurazione modulare, con componenti indipendenti per runtime, memoria, contesto e primitive deterministiche.

C. Configurazione integrata, prevalentemente fondata sull'acquisizione di piattaforme esistenti.

D. Configurazione ibrida preferenziale, ottenuta selezionando le componenti migliori delle precedenti e sottraendo quelle ridondanti.

Tutte devono essere valutate rispetto ai requisiti professionali complessivi di R33, non soltanto rispetto alla possibilità di rispondere a richieste isolate.

## 3. Ambiente Google e servizi professionali

Le capacità e le condizioni commerciali indicate sono da qualificare sul concreto account italiano; la disponibilità non è presunta.

### Gemini Notebook (già NotebookLM)

La ricognizione ha riportato la rinominazione in Gemini Notebook nel luglio 2026, l'introduzione di un computer cloud e di capacità agentiche nel giugno 2026, la generazione di siti interattivi nel novembre 2026 e ulteriori aggiornamenti dei modelli e della ricerca documentale il 9 dicembre. Le capacità riportate comprendono ricerca circoscritta alle fonti, scomposizione di quesiti complessi, ricerca sul web opzionale, elaborazione di materiali, esecuzione di codice, produzione e modifica di file, prosecuzione di elaborazioni in background. I formati da verificare includono DOCX, PDF, Markdown, JSON, XLSX, CSV, PPTX, SVG e rappresentazioni web. Le valutazioni del produttore sulla riduzione delle allucinazioni e l'aumento delle citazioni non sono collaudi forensi indipendenti. Le quote personali riportate erano relative alla capacità computazionale (1x gratuito, 2x AI Plus, 4x AI Pro, 20x/80x Ultra, con finestre e limiti settimanali); non equipararle a un numero certo di incarichi.

Impieghi R33: interrogazione di fascicoli, analisi di contraddizioni, cronologia, ricerca nelle fonti, preparazione udienze, analisi dei sopravvenuti, produzione di elaborati, estrazione JSON per il Frame, analisi del patrimonio metodologico e della documentazione del CANTIERE. Notebook può essere strumento ausiliario, motore cognitivo specialistico o parte di un'esecuzione agentica delegata. Non deve divenire l'unica rappresentazione della conoscenza della pratica. Verificare che gli output siano esportabili, che le citazioni siano riconducibili agli originali e che il contesto possa essere ricostruito fuori da Google.

Le API commerciali di gestione notebook e fonti sono state individuate; non è accertata un'interfaccia ufficiale completa per interrogazione cognitiva, generazione automatica di elaborati, esportazione dello stato o invocazione di tutte le nuove funzioni. La gestione delle fonti non equivale alla disponibilità delle funzioni agentiche attraverso API. È stata segnalata una possibile limitazione della ricerca Enterprise per notebook condivisi ma non posseduti: verificare su due utenti. Non fondare il prodotto su RPC interne, estrazione cookie o autenticazioni non supportate.

### Gemini Agent, Minis e Workspace Studio

L'annuncio Google del 9 dicembre, secondo la ricognizione, descrive un agente professionale in grado di svolgere attività articolate attraverso applicazioni Workspace, con elaborazioni persistenti, attività programmate e approvazioni. I Minis sono agenti specialistici personalizzabili con identità, competenze e risorse; alcuni agenti di gruppo possono avere identità Workspace dedicate. Workspace Studio è il candidato per automazioni dichiarative ordinarie. La disponibilità è progressiva, differente secondo piano e regione. Verificare accesso effettivo in Italia e in una nuova organizzazione, condizioni per account personali e professionali, possibilità di esportare configurazioni, stato e risultati. Non assumere che tutte le capacità annunciate siano già accessibili.

La ricerca ha distinto Gemini Team Standard/Premium da Gemini Enterprise Standard/Plus/pay-as-you-go. È stata riportata l'inclusione di una formula Gemini Team Standard in Workspace e una differenza fra Starter (agente autonomo web/mobile) e Standard/Plus (anche integrazione nelle applicazioni). Da accertare concretamente. L'annuncio riportava disponibilità di Claude Opus/Sonnet 5.5 e futura anteprima OpenAI; i modelli terzi in Gemini Team risultavano a consumo, non compresi nelle quote ordinarie. Non attivare fallback a consumo senza deliberazione. La presenza dei modelli commerciali in Google non sostituisce G0.

### Integrazioni ufficiali e astrazione degli esecutori

R33 deve distinguere modelli, harness esterni, motori specialistici, agenti esterni e strumenti deterministici. Un Evidence Analyst è una identità professionale, non una sessione Gemini, e può utilizzare Notebook, un agente esterno, Claude, GPT o risorse locali. Valutare adapter esecutivi oltre agli adapter cognitivi, senza costruire un sottosistema separato per ciascun protocollo.

| Protocollo/canale | Ruolo |
|---|---|
| MCP | Accesso a strumenti e risorse |
| A2A (Agent2Agent) | Delegazione e interazione fra agenti |
| ACP (Agent Client Protocol, secondo implementazione) | Interazione con harness compatibili |
| API REST e JSON-RPC ufficiali | Operazioni dei servizi e sessioni |
| StreamAssist | Richiesta a determinati agenti registrati in Gemini Enterprise, secondo documentazione |

La ricerca ha individuato registrazione e richiamo di agenti A2A in Gemini Enterprise e StreamAssist con `agentsSpec` per determinati agenti e procedure. Non è accertata la disponibilità degli stessi endpoint nei piani Workspace ordinari, né la possibilità per Minis di invocare direttamente endpoint locali. Un adapter può essere utilizzato dal coordinatore R33 indipendentemente da ciò che Google può richiamare nativamente.

### Prove funzionali Notebook e Agent (fixture comune sintetica)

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

### Fonti e piste da riaprire

- Gemini Notebook, capacità agentiche: https://support.google.com/gemininotebook/answer/16179559
- Annuncio recente su qualità e velocità: https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/
- Gemini Agent e Minis: https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace
- Workspace: https://workspace.google.com/intl/it/
- Google Cloud: documentazione ufficiale Gemini Enterprise, Notebook for business, Agent Platform, A2A, StreamAssist, regioni, billing e licenze, da ritrovare e verificare prima di ogni deliberazione.
- Piste di ricognizione non ufficiali: https://github.com/teng-lin/notebooklm-py ; https://github.com/Rafaspaziani/notebooklm-mcp ; https://github.com/mulyg/notebooklm-mcp . Non sono adapter qualificati né autorizzazione a utilizzare interfacce private.

### M07. Ecosistema Google

Qualificare le capacità native di:

- Google Drive;
- Gemini;
- Gemini Notebook e NotebookLM;
- Workspace Studio;
- Google Docs;
- Gmail;
- Calendar;
- Tasks;
- Antigravity;
- strumenti di automazione, connettori e interfacce ufficialmente disponibili.

Individuare quali funzioni previste da R33 possano essere acquisite direttamente da Google Workspace e quali richiedano integrazioni o componenti indipendenti.

Non duplicare funzionalità già adeguatamente disponibili.

Preservare tuttavia la portabilità del patrimonio cognitivo e metodologico dello Studio.

## 4. Organico professionale e Company Brain

Sedici identità permanenti. Ai tredici ruoli professionali si affiancano il Case Assistant, lo Skill Assistant e il Compliance Sentinel. L’esecutore è lo specialista che assume la responsabilità intellettuale del singolo incarico. È una funzione, senza ulteriore posto in organico. Il termine esecutore professionale va distinto sia dal software che ospita la sessione sia dal Dot R33 · EXECUTOR addetto allo sviluppo. Nessun obbligo di processi sempre accesi. Case Director temporaneo per ogni pratica, responsabile della continuità complessiva, compresi gli atti. Nessun Act Director separato.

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
| Case Assistant | Memoria professionale della singola pratica, dossier informativo e assistenza documentale continuativa |
| Skill Assistant | Conoscenza trasversale dello strumentario dello Studio, selezione e disponibilità tempestiva di competenze, procedure e strumenti |
| Compliance Sentinel | Presidio delle istruzioni originali, dei limiti dell’incarico e delle regole professionali applicabili |

Il Case Director definisce gli obiettivi della pratica, assegna gli incarichi complessi e coordina gli interventi. Quando svolge personalmente un’elaborazione, beneficia dei tre assistenti come ogni specialista. Nessun passaggio obbligatorio per il Case Director durante un normale scambio fra l’esecutore e i suoi assistenti.

Il Case Assistant ha un’identità metodologica comune allo Studio e una continuità distinta per ogni pratica, anche fra sessioni e avvocati diversi. Lo Skill Assistant conosce il patrimonio comune e lavora con una selezione separata per ogni incarico. Il materiale riservato di una pratica non entra automaticamente nelle competenze condivise.

Le identità e le competenze devono essere rappresentate esternamente al codice, portabili fra Minis, harness proprietario, Claude, GPT, Gemini e modelli locali. La delegazione non trasferisce l'autorità sulla pratica. Council, lavoro parallelo, dissenso indipendente e Night Shift sono capacità utilizzabili quando utili, non obblighi per ogni task. Source Validator e Devil's Advocate devono mantenere indipendenza; il Defence Reviewer ha responsabilità distinta. Le decisioni, i contributi e i dissensi degli agenti possono essere conservati nella misura utile a lavoro, ripresa e verifica; non costruire uno storico sistematico delle decisioni degli avvocati.

Il patrimonio professionale deve nascere indipendente fin dall'inizio, anche se la gestione avanzata proprietaria viene differita. Markdown/YAML leggibili, metadati strutturati, versioni, digest, riferimenti, responsabilità e formati portabili. Comprende identità degli specialisti, regole PCR, modelli, metodologie, istruzioni, skill, procedure, checklist, tecniche di ricerca e analisi. Distinguere dati della singola pratica da conoscenze generalizzabili. Nessuna auto-generalizzazione silenziosa da materiale professionale. Gli avvocati devono poter modificare il patrimonio senza conoscere Rust; utilizzare eventualmente NoteCraft come editor/navigatore, non come secondo Company Brain.

ICM (Interpretable Context Methodology) propone risorse organizzate gerarchicamente, con navigazione progressiva invece di riversare tutto il patrimonio nel prompt. Risorse mandatory (caricamento iniziale), required (consultazione verificata prima dell'output), discoverable (accesso mediato), forbidden (estranee/non accessibili). Strategie: A caricamento integrale autorizzato; B selezione centralizzata; C contratto vincolante + navigazione progressiva; D mappa iniziale + navigazione autonoma con invarianti. Valutare ibrido adattivo C/D, non predeterminare vincitore. La mera lettura non prova comprensione o causalità. Separare documenti probatori non fidati dalle istruzioni. Budget dinamico per incarico/modello, contabilizzare payload realmente trasmessi e letture effettive.

I cinque livelli ICM (L0 identità/mappa, L1 routing, L2 contratto di fase, L3 riferimenti/factory, L4 elaborati) non coincidono con i tre livelli cognitivi R33 né con i sette livelli gerarchici contestuali originari. Dei sette livelli originari sono recuperate le denominazioni. La loro applicazione è specificata in M25, senza attribuire alla proposta originaria una formulazione letterale ulteriore. ICM Architect propone cartelle con funzione unica, AGENTS.md conciso, CONTEXT.md con input/processo/output/controlli, navigazione per indici generati, pattern sequence/shelf/catalog, factory separata dai prodotti. Non equiparare link checker a controllo di sicurezza. La ricerca scientifica ICM (https://arxiv.org/abs/2603.16021v2) riporta riduzioni per singola fase rispetto a contesto integrale, non prova una riduzione equivalente di costo totale né qualità forense. Repository: https://github.com/RinDig/icm-architect ; https://github.com/RinDig/Interpretable-Context-Methodology ; https://github.com/agentskills/agentskills .

Nove entità di contratto sperimentale: AgentDefinition (identità, ruolo, mandato); SkillDefinition (versione, digest, provenienza, licenza); ProcedureDefinition (grafo tipizzato); ContextContract (classi delle risorse e incarico); ContextSnapshot (versioni, identità pratica/task, budget, digest); ContextNavigator (list/read/search mediati); ContextManifest (accessi effettivi, risorse, payload, versioni); ProfessionalPatch (base, prima/dopo, motivazione, locator, revisioni, versione); IntentLedger (ripresa e riconciliazione delle operazioni esterne). Non costituiscono necessariamente nove servizi o tabelle separate.

Agent Graph consente procedure dichiarative: condizioni tipizzate, niente eval arbitrario, guardie, passaggi specialistici, fork/join, dissenso, sospensione, gate umano e commit. Iniziare con poche procedure professionali reali: ricerca, analisi documentale, redazione, revisione, confutazione. Una procedura esemplificativa: guardia su snapshot e regole; Act Writer propone patch; Source Validator, Defence Reviewer e Devil's Advocate ricevono la bozza reale e operano indipendentemente; raccolta delle valutazioni; approvazione/rifiuto del preciso contenuto; applicazione deterministica della modifica approvata. Il rifiuto non genera retry automatico. Non impedire l'analisi di una fonte non verificata; impedirne l'uso come fondamento documentato verificato.

Skill Factory: principio edit-source. Quando una correzione ricorre, individuare la causa metodologica, proporre miglioramento della skill, testare con fixture e golden tests, approvare la nuova versione prima dell'uso. Le istanze in corso mantengono le versioni fissate o sono esplicitamente riesaminate, senza mutazioni silenziose. GEPA/gepars, BAML, Cedar e strumenti di valutazione sono candidati, non requisiti autonomi. La Skill Factory avanzata non deve ritardare il primo prodotto. Evitare cinque archivi differenti per ICM, Letta, OpenViking, Agent Graph e GEPA: una sola organizzazione canonica, con eventuali adattamenti.

Maestro https://github.com/josstei/maestro-orchestrate ; README blob 462b7ffd02bfb4f09507383fec24e2c7f7506ef6 v1.6.4 Apache 2.0; scripts/generate.js blob 99a53b6bd20e5bd20078693638fc77c22b1d862f : manifest-expander, file-writer, stale-pruner, payload-builder, registry-scanner, entry-point-expander, runtime-config-map, metadata; dry-run/diff/clean. Genera da src canonico Antigravity/Claude/Codex/Qwen. P0 Brain Compiler, non importare 39 ruoli informatici; SDK adapter da realizzare/provare; pruner solo file generati. Oh My Antigravity https://github.com/HengWeiBin/oh-my-antigravity : hook e continuità, hyperplan/ulw-plan/ulw-loop/pi-goal, verificare reale disponibilità; altri r3dlex/oh-my-antigravity, first-fluke/oh-my-ag, d-s-Choi/oh-my-ag, tern/agy-orchestrator, npintaux/maestro, jggomez/expert-ai-developer-skills (context-guard-gate.js), Autonomous-Agentic-Workflows/antigravity-sdk-python-agent-workflow. Pi Agent Harness, ECC, AGY MCP per distribuzione e skill factory. Nessun sistema amministrativo autorizzazioni o storico indiscriminato decisioni avvocati.

Brain canonico Constitution, Agent, Skill, Procedure, Decision, Knowledge, Template, Evaluation Library, Skill Factory, Runtime Adapters. Recuperare PCR approvate, non inventare o comprimere; separare Pignata/Cau. Skill MD/YAML, manifest, dipendenze, obbligatori, progressive, validazione schema e test. Learn/Hermes/Gembassy per proposte; Maestro/Pi/ECC/AGY per generazione; LegalQuants/L-MARS per metodo; GEPA/Meta-Harness/RRSI per ottimizzazione; Harvey/Stirrup/PCR-LAB per qualificazione. Apprendimento collettivo: skill, agenti, team, contraddittorio, procedure, contesto, strumenti, routing; piste DSPy/MIPRO/TextGrad/AgentSquare/AFlow/ADAS/AgentPrune da verificare. Test indipendenti e holdout, nessun auto-update produzione. Prima Hydrogen/Neon, poi altri runtime; qualità non compensabile.

Priorità immediata: recuperare le skill PCR approvate, individuare originali e lacune, distribuire i primi sei specialisti (Evidence Analyst, Legal Researcher, Source Validator, Act Writer, Act Reviewer, Devil’s Advocate) su Hydrogen/Neon, poi ampliare. Non attendere sviluppo software avanzato. Adattatori e generatori non devono mutare il patrimonio canonico.

### M24. Indipendenza del patrimonio metodologico

La prima unità trasferibile comprende una definizione di agente, una prescrizione, una competenza, un esempio approvato e la relativa prova. Prima di scegliere l’harness occorre poterla ricostituire in due ambienti. La configurazione generata è sostituibile. Il testo canonico e l’ambito della prescrizione sono verificati dopo ogni trasformazione.

| Patrimonio | Contenuto e destinazione |
|---|---|
| Identità e Constitution | Principi comuni e criteri professionali dello Studio |
| Prescrizioni | Regole vigenti, ambito, eccezioni espresse e controlli pertinenti |
| Organico | Definizioni permanenti, competenze richieste e confini dei ruoli |
| Skill e procedure | Metodo, prerequisiti, operazioni e condizioni di arresto |
| Conoscenze professionali | Contenuti derivati con provenienza e validità |
| Modelli ed esempi | Testi approvati, destinazione e parti protette |
| Capacità | Catalogo comune, API, MCP, CLI e adattatori effettivamente disponibili |
| Verificatori | Criteri e prove riproducibili. Risposte riservate separate dal materiale di lavoro |

Il candidato per lo scambio delle conoscenze derivate è [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format). Applicare la [specifica](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) fissando la revisione e distinguendola dalle [indicazioni sulla versione 0.3](https://cloud.google.com/blog/products/data-analytics/introducing-okf-v0-3). Provare andata e ritorno di testo, metadati YAML, indici, relazioni, provenienza e riferimenti. Una perdita di significato limita l’uso al sottoinsieme fedele. Nessuna conversione generalizzata degli atti in Markdown.

Il patrimonio cognitivo e metodologico dello Studio deve appartenere allo Studio, non ai singoli agenti, ai modelli, agli harness o ai fornitori.

Deve comprendere, fra l'altro:

- regole professionali;
- metodologia forense;
- criteri redazionali;
- competenze;
- procedure;
- modelli;
- esempi approvati;
- casi di prova;
- strumenti;
- identità e mandati degli specialisti.

La sostituzione di un modello o di un harness non deve comportare la ricostruzione del patrimonio.

### M25. ICM Architect

Acquisire e qualificare l'Interpretable Context Methodology e la relativa skill ICM Architect.

Approfondire:

- organizzazione gerarchica del contesto;
- file di orientamento;
- cataloghi;
- navigazione progressiva;
- Sequence, Shelf e Catalog;
- file CONTEXT.md;
- separazione delle informazioni per funzione;
- caricamento selettivo dei riferimenti;
- Walk Test;
- capacità di orientamento di un nuovo agente privo della storia conversazionale.

L'ICM deve essere valutato come metodologia informativa portabile, non necessariamente come ulteriore runtime.

#### Gerarchia del contesto, prevalenza e pertinenza

| Livello | Perimetro | Applicazione al singolo incarico |
|---|---|---|
| L1 | Regole dello Studio | Prescrizioni inderogabili, integrità, riservatezza e standard comuni |
| L2 | Competenze dello specialista | Identità, mandato, metodo e limiti del ruolo investito |
| L3 | Materia | Regole, fonti e procedure specialistiche pertinenti |
| L4 | Pratica | Parti, obiettivi, accordi, fatti e stato del fascicolo |
| L5 | Questione del Frame | Problema da risolvere, dipendenze e punti controversi. Prima del Frame basta un riferimento alla questione nel documento vigente |
| L6 | Fonti ed evidenze | Originali, passi esatti, fonti avverse, provenienza e versione |
| L7 | Incarico e stato dell’attività | Richiesta letterale, revisione di base, limiti della modifica e risultato atteso |

La prevalenza disciplina i conflitti fra istruzioni. La pertinenza determina quali materiali occorrono per il problema. Un compito particolare non deroga implicitamente alle regole inderogabili. Un documento sopravvenuto può invece smentire una ricostruzione precedente, indipendentemente dal livello al quale era stata formulata. Nessuna precedenza numerica fra prove.

Lo Skill Assistant presidia prevalentemente L1–L3, il Case Assistant L4–L6. Il Compliance Sentinel mette in relazione i vincoli pertinenti dei diversi livelli con l’incarico corrente. L7 è comune ai quattro partecipanti. Il passaggio fra livelli resta libero quando serve un riscontro. Le cartelle ICM organizzano la navigazione, le profondità di OpenViking graduano il dettaglio, le classi di esecuzione individuano chi svolge l’operazione. Le quattro disponibilità di M40 descrivono ciò che è già pronto. Nessuna di queste classificazioni sostituisce le altre.

### M26. Infinite Brain OS

Sottoporre [Infinite Brain OS](https://github.com/starmynd-org/infinite-brain-os) e [Infinite Brain Harness](https://github.com/starmynd-org/infinite-brain-harness) a una prova per sottrazione. ICM orienta la navigazione, Agent Skills contiene la competenza, OKF descrive la conoscenza derivata. Esaminare nei due progetti schemi e registri, _system/validate.sh, sync-adapters.sh, .claude/CAPABILITIES.md, separazione fra internal/, external/ e applicazioni, router delle disposizioni, feedback e docs/ooda-infinite-brain-map.html. Verificare la disponibilità alla revisione scelta prima del riuso. Confrontare la generazione degli adattatori con Maestro sullo stesso inventario. Rimuovere a turno ogni componente e misurare risorse irraggiungibili, dipendenze perdute, difformità e interventi manuali. Una seconda copia da mantenere a mano è motivo di esclusione.

L’[architettura v3.1 di Infinite Brain OS](https://github.com/starmynd-org/infinite-brain-os/blob/c8f61e5499b31ee814ab0466a7a66951f318ab0b/docs/retrieval.md) usa lettura diretta, ricerca testuale e selezione dei file nel deposito locale. La revisione esaminata coincide con quella censita c8f61e5. Per R33 provare la stessa navigazione sulle risorse testuali controllate, mantenendo Drive quale fonte. I documenti scansionati richiedono anche estrazione verificata. Una ricerca sul testo disponibile non dimostra di aver coperto un allegato illeggibile.

[infinite-brain-harness](https://github.com/starmynd-org/infinite-brain-harness/tree/542b0b1402ba2a1ad75283fa570a91d50ea2be19) aggiunge orientamento, registro dei depositi, avvio e sincronizzazione. Acquisire il censimento di ruoli, competenze e comandi, una mappa per dominio generata dagli identificativi e la verifica delle versioni alla sincronizzazione. Separare risorse approvate e sperimentali. Scartare la moltiplicazione dei Brain e la sincronizzazione indiscriminata fra ambienti. La prova di uscita cancella la vista derivata, la ricostruisce e controlla che gli stessi identificativi conducano alle stesse fonti.

Esaminare il repository Infinite Brain OS quale possibile donatore di convenzioni, schemi e validatori.

Approfondire la rappresentazione delle entità:

- agenti;
- skill;
- procedure;
- regole;
- strumenti;
- conoscenze;
- pratiche;
- documenti;
- elaborati.

Valutare le relazioni tipizzate fra tali entità e la possibilità di consentire agli agenti una navigazione trasversale del patrimonio cognitivo.

Acquisire selettivamente le convenzioni utili, evitando strutture eccessivamente pesanti.

Particolare interesse rivestono:

- distinzione fra bozza e canone approvato;
- provenienza delle informazioni;
- validazione deterministica;
- regole di promozione delle conoscenze;
- distinzione fra correzioni circoscritte e regole generali dello Studio.

### M27. Organizzazione gerarchica e relazionale

Una nota atomica riferisce una proposizione a una questione e a una fonte mediante identificativo, revisione, posizione, impronta, natura dell’affermazione e relazione tipizzata. Le relazioni “sostiene”, “contraddice”, “precisa” e “sostituisce” producono due percorsi dallo stesso legame. Da una questione si raggiungono anche gli elementi contrari. Dalla fonte si risale a tutte le questioni e ai passaggi che vanno riesaminati. Una nuova revisione invalida i rinvii interessati. Un secondo documento incompatibile mantiene visibili entrambi gli originali. Se si modifica soltanto un dato di agenda, il sistema riesamina i collegamenti a quel dato senza alterare le fonti. Le viste per dominio sono rigenerabili, senza duplicazione documentale, piattaforma di analisi aziendale o sviluppo anticipato del Frame.

La struttura delle cartelle di Google Drive deve rimanere facilmente comprensibile e utilizzabile dagli avvocati.

Valutare la possibilità di affiancarle una rappresentazione relazionale destinata agli agenti, senza duplicare i documenti originali.

Il medesimo documento, la medesima skill o il medesimo esempio professionale possono essere pertinenti a più pratiche, questioni, procedure e specialisti.

La rappresentazione delle relazioni deve consentire un recupero più efficiente del contesto senza imporre la creazione di un secondo archivio canonico.

#### Cartelle e relazioni utilizzabili senza un secondo archivio

I dati quantitativi, come importi, date e conteggi, richiedono campi interrogabili e calcoli riproducibili. I contenuti qualitativi, come una strategia, una clausola o una preferenza di redazione, richiedono il testo e le relazioni che gli danno significato. Il valore estratto e il documento che lo giustifica devono rimanere collegati.

La proposta Infinite Brain OS consente di descrivere un oggetto una volta e di raggiungerlo da più percorsi. A un’identità stabile corrispondono tipo, titolo, collocazione, provenienza, versione e relazioni esplicite. Una skill richiede una procedura, la procedura impiega uno strumento, un esempio illustra la skill, una fonte sostiene o contraddice una specifica proposizione. Il collegamento riporta all’oggetto autorevole anche dopo uno spostamento.

Valutare le convenzioni di cartella condivisa, cataloghi, schede Markdown con metadati, collegamenti bidirezionali e controlli strutturali del validatore. Non imporre all’avvocato identificativi tecnici nei nomi delle cartelle. L’indice relazionale può essere generato da file leggibili. Una vista grafica è facoltativa. Il controllo dei collegamenti rileva percorsi inesistenti, oggetti orfani e riferimenti a versioni superate. La validità del collegamento lascia impregiudicata la fondatezza dell’affermazione.

Prova di navigazione a freddo. Uno specialista parte dalla sola mappa, raggiunge l’istruzione e la fonte pertinenti, rende conto del percorso e ritrova il documento dopo la sua ricollocazione. Ripetere su altro esecutore e senza il programma che ha generato la mappa.

### M28. Standard delle competenze

Adottare quale riferimento lo standard aperto Agent Skills, previa verifica della compatibilità effettiva con gli esecutori selezionati.

Considerare la struttura:

- SKILL.md;
- references;
- scripts;
- assets.

Privilegiare il caricamento progressivo delle istruzioni, dei riferimenti, degli esempi e degli strumenti.

Evitare di includere indiscriminatamente tutte le competenze nel contesto iniziale di ciascun agente.

### M29. Skill Factory

Progettare un procedimento prevalentemente agentico per la creazione, qualificazione, aggiornamento e distribuzione delle competenze professionali.

Il procedimento deve poter utilizzare:

- Gemini Notebook e NotebookLM;
- ricerca specialistica;
- documentazione normativa e giurisprudenziale;
- elaborati professionali approvati;
- esempi positivi e negativi;
- intervista mirata all'avvocato;
- generazione delle istruzioni;
- separazione delle operazioni deterministiche;
- validazione strutturale;
- collaudo su casi sintetici;
- verifica su modelli differenti;
- correzione e approvazione.

Valutare la metodologia secondo cui un Notebook dedicato a una competenza raccoglie fonti, materiali ed esempi, per poi consentire la generazione di una skill portabile.

Non presumere che le procedure di importazione ed esportazione delle skill siano già automatizzate o uniformi fra tutti i fornitori.

#### Dall’esempio approvato alla competenza portabile

Una proposta dei consulenti usa tre o quattro esempi positivi omogenei, controesempi e una breve intervista sulle ragioni delle scelte. Il materiale può essere raccolto in un Notebook dedicato. Le regole comuni sono richiamate una sola volta. Separare la definizione leggibile, i riferimenti, gli esempi, gli script deterministici, gli adattamenti per modello e le istruzioni di distribuzione. Il pacchetto esportato deve poter essere ricostruito senza il Notebook.

Una prima prova può impiegare cinque–dieci casi sintetici, comprendenti errori ricorrenti e modifiche circoscritte, su almeno due ambienti. La risposta di riferimento resta separata dal materiale mostrato al modello. Controllare anche disattivazione, sostituzione di versione e regressioni sulle competenze esistenti. Distinguere il contributo di SkillOpt, GEPA e Meta-Harness alla proposta di miglioramento dal potere dell’avvocato di approvarla. I generatori Maestro e Uliya vanno confrontati sul trasferimento della stessa competenza, senza mantenerne copie metodologiche indipendenti.

### M30. Uliya Skill Kit

Esaminare il kit UGREEN quale possibile fonte di schemi, procedure e strumenti di generazione delle skill.

Non assumere la necessità di utilizzarlo nel suo ambiente proprietario.

Acquisire soltanto eventuali principi o componenti che offrano un vantaggio effettivo rispetto allo standard Agent Skills e ai generatori già disponibili.

### M31. Conservazione e aggiornamento della metodologia

L’obsolescenza differenziata (Rot Rate) si tratta mediante provenienza, validità, dipendenze e condizione di riesame per risorsa. Una nuova versione del connettore riapre la prova di quell’adattatore. Una sopravvenienza normativa richiede di verificare le conoscenze e le procedure che ne dipendono. Una nuova produzione incide sui passi interessati della pratica. Un errore ricorrente apre una prova sulla skill. Un cambio di modello richiede la riqualificazione delle capacità interessate. Identità e prescrizioni professionali approvate conservano efficacia fino a una modifica competente. Non introdurre un ulteriore servizio di manutenzione.

La creazione di nuove skill non autorizza modifiche arbitrarie delle regole professionali già approvate.

Distinguere rigorosamente:

- correzione relativa a un singolo elaborato;
- preferenza occasionale;
- direttiva applicabile alla pratica corrente;
- regola generale dello Studio.

Soltanto previa approvazione del committente una correzione specifica può essere trasformata in una regola metodologica generale.

### M54. Organico agentico

Restano confermati:

- organico permanente degli specialisti;
- assistenza informativa per pratica e assistenza strumentale trasversale, entrambe disponibili a ogni specialista investito di un incarico;
- identità indipendenti dal modello;
- attivazione dinamica delle istanze;
- Case Director temporaneo per pratica;
- indipendenza del Devil's Advocate;
- indipendenza del Source Validator;
- accesso al patrimonio condiviso;
- assenza di un Act Director autonomo.

La semplicità dell'infrastruttura non deve essere ottenuta rinunciando surrettiziamente alle funzioni distintive dell'organico R33.

## 5. Assistenza informativa, metodologica e di conformità, gestione del contesto e continuità cognitiva

CodMate https://github.com/loocor/codmate : SwiftUI/AppKit Swift 6, Apache 2.0 dichiarata, Ghostty MIT ma embedding derivato Aizen GPL3 (THIRD-PARTY-NOTICES blob 146d26aa35f7622b775f41228660473fae868d36), progetto verso archiviazione. SessionIndexer blob 31f6c2abda66c4b8c8f6f5eed1be75e4db1cd00b, SessionTimelineLoader f72c87d4e440137f78facd14faa355167cabb119 (JSON non decodificabile ignorato), SessionActions cd09ad6fd427aa8da7303ccde54deb81916668c4, CodexConfigService 95daf79a68cea9ce2bc751a4fa2530a746fcd347 (scrittura TOML), SessionsDiagnosticsService c31c38488d0a2fad222748439f1691a756b35113, SessionIndexSQLiteStore f8379db23ab656868feb37434959248bb813f752 (cache ricostruibile), SessionCacheStore e722c89fbea7f2ae0de8a55aeaabfb72d37b44f5 (JSON, errori ignorati). Recuperare normalizzazione sessioni, timeline, diagnostica e viste; preferire API ufficiali; non prova continuità operativa. Antigravity adapter e fork non verificati.
MCPMate https://github.com/loocor/mcpmate : AGPL-3.0-only anche capability-store e llm; Cargo blob dd13ba1100b78a8efef86a5d56397cb8eec91671 Rust2024, rmcp=3.0.1, SQLx, Tokio; identity.rs f7d7d9603718511c4800595ee17746dc9e9bab3a SHA256 JSON canonico CapabilityRefId/CapabilityId/SurfaceManifestId; cache.rs 246022dd79042d9bdfd83dc6a3d30df46dccdbf6 raw/projection LRU, invalidazione, single-flight; bridge.rs fb77935684ae30ecd0b7ee0a258eec0c5fb26d1c stdio/HTTP, notifiche. Transparent/Hosted/Unify dichiarati. Priorità catalogo trasversale e proiezioni per ruolo, progressive discovery, confronto con SDK lazy tools. AGPL da qualificare, servizio separato non esenzione automatica; no import indiscriminato. Riduzione token da misurare, non inferire dalla cache.
ICM RinDig/icm-architect e Interpretable Context Methodology distinti da peaknr35/ICM-Memory-Agent; stage contracts, CONTEXT.md, walk test, routing sezioni. OpenViking gerarchia e L0/L1/L2 profondità distinta dai livelli R33, AGPL core e licenze SDK da qualificare. Claude Mem https://github.com/thedotmack/claude-mem e Antigravity Mem https://github.com/blackmoon87/antigravity-mem : search/timeline/get_observations, recupero progressivo, licenza per commit/fork (Claude Mem corrente dichiarata Apache2, precedenti AGPL); compressione locale e fedeltà da provare. Hermes per sessioni/checkpoint, non assimilare ripristino file a stato durevole. Memory: conversazione runtime, checkpoint cognitivo con questioni aperte, acquisizioni ancorate, ipotesi e dissensi; stato operativo separato e idempotente; Frame futuro unico patrimonio della pratica. No audit amministrativo, no memoria concorrente. Contesto con obbligatori deterministici, dipendenze, lessicale/semantico, rerank, decision models, scoperta autonoma e sufficiency gate. Piste da verificare: Self-RAG, Adaptive/Corrective RAG, active retrieval, Letta, Mem0, Zep/Graphiti, A-MEM. Context guard non può troncare materiali rilevanti.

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

Continuità conversazionale, cognitiva e operativa distinte. Le risorse obbligatorie non possono essere escluse da ranking probabilistico. Conservare checkpoint semantici con fonti, questioni aperte, ipotesi e dissensi; non pretendere accesso al ragionamento interno non esposto.

### M32. Distinzione delle forme di memoria

Separare funzionalmente:

A. Patrimonio metodologico dello Studio.

B. Memoria documentale e probatoria.

C. Stato operativo corrente delle elaborazioni.

D. Memoria esperienziale e conoscenze maturate dagli agenti.

E. Stato tecnico di esecuzione degli incarichi.

Tali funzioni possono essere implementate mediante componenti comuni, ma non devono essere concettualmente confuse.

In particolare, lo stato operativo corrente e il testo approvato non possono essere affidati esclusivamente a un recupero probabilistico della memoria.

### M33. Hindsight

Qualificare Hindsight con particolare riferimento a:

- Retain;
- Recall;
- Reflect;
- Memory Banks;
- Mental Models;
- Knowledge Pages;
- memoria temporale;
- ricerca semantica e lessicale;
- relazioni fra entità;
- consolidamento delle conoscenze;
- MCP;
- SDK;
- esportazione;
- portabilità;
- costi delle operazioni di acquisizione e consolidamento.

Valutare l'utilità di Hindsight per la memoria condivisa degli agenti, per la continuità delle elaborazioni e per il recupero di conoscenze maturate in precedenza.

Non trattare i fatti estratti da Hindsight come fonti probatorie autonome.

### M34. GBrain

Qualificare GBrain con particolare riferimento a:

- patrimonio Markdown;
- relazioni tipizzate;
- ricerca testuale;
- ricerca semantica;
- grafo conoscitivo;
- interrogazione senza chiavi API nelle modalità che lo consentono;
- database locale;
- MCP;
- rigenerabilità degli indici;
- rettifica delle informazioni.

Verificare specificamente le prestazioni su documenti lunghi, fonti conflittuali, cronologie complesse e informazioni modificate nel tempo.

I consulenti hanno espresso valutazioni differenti su GBrain: esclusione, mantenimento in riserva e adozione quale indice principale.

Non assumere una decisione sulla base del solo numero delle preferenze.

### M35. Letta e MemGPT

I [Memory Blocks](https://docs.letta.com/guides/agents/memory-blocks/) suggeriscono la scomposizione per funzione. La [manutenzione differita](https://docs.letta.com/configuration/memory) va distinta dalla specifica implementazione del deposito, che nella documentazione corrente comprende MemFS. Il Case Assistant prepara rinvii e contraddizioni. Lo Skill Assistant controlla versioni e compatibilità. La fonte decisiva e le istruzioni attive servono subito. Durante le pause si possono ricostruire indici, segnalare duplicati e preparare proposte. La pubblicazione della vista derivata avviene in una sola transazione se revisione, dipendenze e competenze sono ancora valide. Una modifica concorrente impone di ricalcolare la parte interessata. Nessun aggiornamento differito può riscrivere il testo approvato.

Inserire Letta fra i possibili donatori delle funzionalità di gestione attiva della memoria.

Approfondire:

- Memory Blocks;
- memoria attiva e memoria esterna;
- agenti dedicati alla manutenzione del contesto;
- sleep-time agents;
- aggiornamento asincrono;
- interoperabilità fra modelli;
- continuità fra sessioni.

Verificare se tali funzionalità possano essere acquisite selettivamente oppure richiedano l'adozione dell'intero runtime.

Qualificare anche la dipendenza dalle API a consumo.

### M36. Unicità delle fonti e degli indici

#### Scelta della memoria in base all’errore osservato

| Candidato | Funzione da isolare | Prova che ne giustifica l’inserimento |
|---|---|---|
| Lettura diretta, relazioni esplicite e indice lessicale | Passaggio fra sessioni mediante riferimenti stabili | Riprendere da un altro esecutore e recuperare originali e fonti contrarie dopo la ricostruzione |
| [honcho](https://github.com/plastic-labs/honcho/tree/f066f66692731cbd50aac907216efd47c2c73aed) | Modelli di soggetti e interazioni condivise fra sessioni | Distinguere le preferenze dei due avvocati, correggere un’attribuzione e verificare che una deduzione errata non si propaghi agli altri agenti |
| [cognee](https://github.com/topoteretes/cognee/tree/21d8e0fc61713c499afe37b37310a8527a9de000) | Ricerca per entità e relazioni fra documenti | Recuperare un collegamento assente dalla ricerca diretta, verificarlo e rimuoverlo dalle risposte quando cade il presupposto |
| Hindsight | Richiamo temporale | Distinguere quanto risultava alla data richiesta dalla rettifica sopravvenuta |
| GBrain | Indice relazionale sostituibile | Recuperare un nesso omesso anche dopo una ricostruzione completa |
| Letta | Manutenzione attiva e differita | Impedire che una scrittura in ritardo ripristini un’informazione superata |
| OpenViking | Orientamento progressivo | Raggiungere la fonte completa senza perdere allegati né mostrare risorse estranee |

Per ogni riga misurare separatamente condivisione fra specialisti, cambio di sessione e di harness, recupero per relazione e per data, rettifica, invalidazione a cascata, consolidamento, esportazione e reimportazione su deposito vuoto. Nel costo includere scritture, inferenze differite, letture, indicizzazione, gestione e ripristino. Honcho e Cognee documentano integrazioni MCP. Verificare su ciascun canale l’accesso circoscritto, la restituzione degli identificativi e la cancellazione delle derivazioni. Un collegamento MCP non garantisce portabilità. Prima dell’estrazione isolare client, servizio e dipendenze. I risultati promozionali non determinano la graduatoria. Nessuno di questi sistemi conserva in via esclusiva originali, stato corrente o parti approvate.

Confrontare almeno:

- ricerca nativa Google Drive;
- ricerca deterministica mediante SQLite FTS5 o primitive equivalenti;
- GBrain;
- Hindsight;
- combinazioni selettive dei precedenti.

Evitare di installare contemporaneamente più motori per la medesima funzione senza un vantaggio dimostrabile.

Ogni memoria derivata deve poter essere ricondotta alle fonti originali.

Considerare identificativi Drive, revisioni, hash, locator, pagine, paragrafi e riferimenti temporali.

Prevedere la corretta invalidazione delle informazioni derivate quando la fonte venga modificata o rettificata.

#### Tre alternative per il recupero e una per la manutenzione attiva

1. **Drive e ricerca deterministica.** Accesso per ID e revisione, navigazione ICM, ricerca per identificativi e lessico con FTS5 dove necessario. Funziona da termine di confronto anche quando si adotta la ricerca semantica. Verificare allegati privi del termine cercato, documenti omonimi e identificativi quasi uguali.
2. **GBrain come proiezione ricostruibile.** Confrontare indicizzazione testuale senza embedding e ricerca ibrida sul medesimo campione. Valutare copia locale di sola lettura, database incorporato o servizio separato. Una rettifica in Drive deve prevalere sulle schede obsolete. Dimostrare che, eliminato l’indice di prova, esso possa essere rigenerato senza perdere una sola acquisizione professionale.
3. **Hindsight come memoria derivata.** Distinguere acquisizione, richiamo e riflessione. Verificare separazione delle pratiche, collocazione temporale, costo di consolidamento e ritrattazione di un’informazione errata anche nelle pagine derivate. Confrontare accesso MCP, SDK o vista a file ove disponibili. Un’inferenza rimane tale anche dopo molti richiami.
4. **Letta/MemGPT come possibile manutentore.** Provare blocchi attivi ed esterni, consolidamento durante la pausa ed esportazione. Una proposta asincrona calcolata prima di una correzione non può ripristinare lo stato superato. Conservare questa funzione solo se supera l’alternativa leggera basata su stato corrente, eventi di sessione e aggiornamenti selettivi.

Il nodo conserva lo stato operativo indispensabile. Il patrimonio durevole appartiene a Drive, comprese le schede professionali validate. Se l’indice è l’unico luogo dal quale si può ricavare una conoscenza essenziale, la prova di portabilità è fallita. Un servizio di memoria non sostituisce il backup.

### M37. Distinzione epistemica

Per ogni affermazione distinguere quando il fatto sarebbe avvenuto, quando la relativa informazione è pervenuta allo Studio e quale fonte la sostiene. Lasciare esplicita una data incerta. In una ricostruzione riferita a una data anteriore non attribuire all’avvocato conoscenze acquisite successivamente. Una produzione più recente non è per questo più attendibile. Conservare separatamente allegazione, fatto documentato, valutazione e inferenza.

Confrontare [Graphiti](https://github.com/getzep/graphiti), Cognee, Hindsight e GBrain con la ricerca diretta su due serie distinte, una rettifica della medesima fonte e due prove autonome in contrasto. Acquisire anzitutto il criterio temporale. Un nuovo database richiede un vantaggio verificato nella ricostruzione e un costo di esercizio sostenibile.

Preservare rigorosamente la distinzione fra:

- documento originale;
- fatto documentato;
- allegazione di parte;
- contestazione;
- osservazione;
- valutazione professionale;
- inferenza agentica.

La presenza di una citazione documentale non trasforma automaticamente un'allegazione in fatto provato.

La classificazione deve rispettare la natura giuridica e probatoria dell'informazione.

### Ripartizione delle responsabilità

La gestione del contesto è una funzione unitaria ripartita fra tre assistenti autonomi. Lo specialista incaricato riceve le parole originali dell’avvocato, comprende il problema, decide quali risorse utilizzare, sviluppa il ragionamento e formula la risposta. Gli assistenti lo mettono in condizione di lavorare senza interporre un filtro fra lui e l’avvocato. Le istanze operative dei quattro partecipanti sono sostituibili. Il pacchetto di lavoro è una vista dello stato vigente, ricostruibile dalle fonti, senza copia autonoma della pratica. Il nucleo verifica revisione, identità del documento, localizzazione letterale, integrità e differenze rispetto alla base. La pertinenza e il valore dell’elemento richiedono giudizio professionale. Le modalità senza ingresso cognitivo costituiscono soltanto termini di confronto sperimentale.

#### Scheda di riscontro

Per ogni proposizione derivata conservare, se applicabili, soggetto che l’afferma, qualificazione epistemica, data del fatto distinta dalla data della fonte, riferimento all’originale, revisione, posizione, passo esatto, elementi contrari e dipendenze. Una dichiarazione della controparte prova anzitutto che quella dichiarazione è stata resa. Per elevare il contenuto a fatto documentato occorre individuare il riscontro ulteriore pertinente. La correzione di una fonte riapre le valutazioni che vi si fondano senza modificare automaticamente il testo già approvato.

### M38. Requisito fondamentale: natura multi-iterativa del lavoro forense

Il lavoro professionale dello Studio è l'esatto contrario del one-shot.

La preparazione di un atto giudiziario, di un parere complesso o di una strategia difensiva costituisce un processo unitario di elaborazione progressiva, che può comportare cento, duecento, cinquecento o più interazioni, distribuite nell'arco di giorni o settimane.

L'esperienza concreta del committente evidenzia come tali elaborazioni superino frequentemente persino le ampie finestre contestuali dei modelli frontier.

Ne conseguono compattazioni automatiche, apertura di nuove conversazioni, ricostruzioni manuali del contesto e possibili perdite di informazioni, correzioni e istruzioni rilevanti.

Questa caratteristica deve assumere il rango di requisito architetturale fondamentale e informare l'intera progettazione di R33.

#### Tre identità di assistenza e una prima implementazione comune

Il Case Assistant fornisce all’esecutore ciò che deve conoscere. Lo Skill Assistant gli fornisce ciò che deve saper fare. Il Compliance Sentinel gli ricorda ciò che deve rispettare. Le tre identità restano distinte. La prima prova impiega una medesima implementazione agentica generalista, istanziata con competenze e istruzioni di ruolo separate. Modello, librerie e harness possono coincidere. La scelta del modello per ciascun ruolo dipende dall’adeguatezza dimostrata nella prova professionale.

Prima configurazione con esecutore di elevata capacità e modello intermedio comune ai tre assistenti. Verificare selettivamente il passaggio a un modello più capace per la rilevanza giuridica di una fonte o una violazione sostanziale del mandato. Tenere costanti gli altri ruoli. La disponibilità permanente si ottiene mediante attivazione per evento, richiesta o cambiamento della fase. Il coordinatore comune cura consegna, dipendenze e scadenza degli apporti. Nessun ulteriore coordinatore della triade.

Il nome Compliance Sentinel è provvisorio. La prima prova riguarda l’aderenza al mandato. Il Sentinel confronta la richiesta con le istruzioni applicabili e segnala lo scostamento indicando la regola e il passo interessato. L’ipotesi da collaudare combina il confronto deterministico di revisioni, passi e sezioni con l’esame del significato di una correzione. Il nucleo conserva i controlli di integrità, il Source Validator verifica le fonti e il Devil’s Advocate esamina le obiezioni. Restano all’avvocato le decisioni professionali. Nessun potere autonomo di modifica dei testi o di approvazione deriva dal ruolo di assistenza.

Prima della stesura distinguere prescrizioni dello Studio, del singolo avvocato, della pratica, dell’elaborato e della sola modifica. Durante il lavoro richiamare il vincolo al passaggio pertinente. Alla consegna rilevare scostamenti residui, contenuti espunti o reintrodotti, citazioni parafrasate, fatti e fonti inventati, alterazioni di parti approvate, difformità stilistiche, attività dichiarate senza riscontro e lacune taciute. Il revisore finale conserva un giudizio autonomo sull’elaborato complessivo.

[CLIF](https://arxiv.org/abs/2612.12404) orienta la prova di vigenza, eccezione, sostituzione e cessazione. [Role-aware Heuristic Episodic Attention](https://aclanthology.org/2026.aacl-long.183/) suggerisce di distinguere le istruzioni dalla memoria episodica. Questo riferimento è distinto dal donatore REA per lo sviluppo applicativo. Usare lo schema evento, condizione e intervento di [AgentSpec](https://arxiv.org/abs/2503.18666) nei controlli già previsti prima di valutare il [framework](https://github.com/haoyuwang99/AgentSpec). Dopo compattazione e cambio di modello si ricostituiscono le prescrizioni vigenti. Un’eccezione circoscritta non si propaga ad altri incarichi.

Esempio. L’avvocato autorizza una rettifica nella motivazione lasciando ferme le conclusioni. Il Case Assistant individua l’originale e il documento contrario. Lo Skill Assistant prepara il metodo di confronto. Il Sentinel richiama il limite della rettifica e segnala se il risultato incide sulle conclusioni o presenta un’allegazione come fatto accertato. Lo specialista espone l’incompatibilità e mantiene intatto il testo protetto. Se una nuova istruzione cambia il perimetro, il rilievo va rivalutato sulla nuova base.

### M39. Ingresso cognitivo universale e lavoro in parallelo

Ogni richiesta dell’avvocato, scritta o dettata, anche brevissima, raggiunge in parallelo l’esecutore, il Case Assistant, lo Skill Assistant e il Compliance Sentinel. I quattro ricevono il medesimo testo originale. Ciascuno consulta poi le sole risorse pertinenti alla sua funzione. Per un incarico già avviato resta centrale lo specialista che lo sta svolgendo.

L’esecutore può iniziare a ragionare subito. Nel frattempo il Case Assistant individua la pratica, ricostruisce lo stato del lavoro e prepara le fonti. Lo Skill Assistant identifica l’operazione, i metodi, le skill e gli strumenti utilizzabili. Il Compliance Sentinel individua le direttive e i limiti da rispettare. I tre assistenti operano autonomamente e in parallelo. Ciascuno può iniziare senza attendere la conclusione degli altri.

Per un incarico complesso il Case Director può investire più specialisti. Ciascuno dispone di un’assistenza commisurata alla propria funzione. Il redattore e il revisore antagonista possono avere bisogno di materiali e strumenti differenti davanti al medesimo mandato.

La distribuzione universale della richiesta non impone quattro elaborazioni estese. Se quanto già predisposto è sufficiente, l’assistente può confermarne la validità senza ricaricarlo. L’esecutore attende soltanto gli elementi che condizionano la conclusione interessata. Se la pratica è incerta, nessun fascicolo viene aperto per tentativi mescolandone i dati.

### M40. Manutenzione permanente del contesto e preparazione anticipata

[COMPASS](https://aclanthology.org/2026.acl-long.152/) offre un confronto per la separazione fra esecuzione, supervisione e organizzazione del contesto. La suddivisione dei compiti R33 si valuta autonomamente. Con [Proactive Agent e ProactiveBench](https://arxiv.org/abs/2410.12361) distinguere intervento utile e tempestivo, omissione, ritardo e interruzione inutile. Ispirandosi a [PASTE](https://arxiv.org/abs/2603.18897), anticipare soltanto letture e preparazioni reversibili consentite. Tenere il risultato isolato finché incarico, revisione e necessità non siano confermati. Misurare il costo delle anticipazioni inutilizzate.

Il Case Assistant conosce storia, obiettivi e problemi della pratica. Presidia agenda, scadenze, interlocuzioni, accordi, fatti, allegazioni, prove, orientamenti del cliente, strategie tentate o escluse con le ragioni ancora utili, documenti sopravvenuti, ricerche normative e giurisprudenziali, elaborati e revisioni. Prepara in anticipo gli originali, i passi e i precedenti pertinenti. Per una nuova ricerca specialistica può richiedere il contributo del Legal Researcher e per l’esame di una produzione quello dell’Evidence Analyst. Segnala spontaneamente un fatto trascurato, un vincolo concordato o una circostanza contraria che potrebbe mutare il ragionamento.

Distingue versioni obsolete e duplicazioni dalle contraddizioni autentiche tra fonti. Rimuove dal contesto attivo le prime quando superate. Espone le seconde con entrambi i riferimenti, senza appianarle. La memoria storica utile alla pratica rispetta i limiti di M48.

Lo Skill Assistant svolge la funzione della strumentista. Conosce Company Brain, skill e compatibilità, regole redazionali, preferenze dell’avvocato, procedure, banche dati, modelli di atto, esempi approvati, strumenti, specialisti disponibili e peculiarità di ciascun esecutore. Segue lo svolgimento del lavoro e anticipa lo strumento successivo. Porge quello pertinente, nella versione approvata e nella forma utilizzabile dal destinatario, senza trasferire l’intero catalogo, impartire lezioni superflue o dirigere il merito dell’elaborazione. La disponibilità di uno strumento non ne autorizza l’impiego con effetti esterni.

Per [Tool Context](https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context) e [Advanced Tool Use](https://www.anthropic.com/research/advanced-tool-use) confrontare ricerca degli strumenti, caricamento progressivo delle definizioni, chiamate programmate e riduzione delle risposte mediante AXI. Provare per ciascun canale abbonamento, applicazione ufficiale, CLI, SDK e API a consumo separatamente. Una funzione documentata per API non si presume disponibile nel piano dello Studio. Il catalogo comune resta interrogabile se la prima selezione è incompleta. Nessuna riduzione della risposta sostituisce la lettura letterale del passo decisivo.

Una sentenza pertinente alla questione e il suo passo letterale competono al Case Assistant. La scelta della banca dati, della procedura di ricerca e del metodo per verificarla compete allo Skill Assistant. La valutazione della sua portata spetta allo specialista incaricato.

I tre assistenti devono predisporre, aggiornare, ordinare e integrare dinamicamente il contesto dell'esecutore, evitando che quest'ultimo sia costretto a elaborare ripetutamente l'intera storia della conversazione, comprese informazioni superate, bozze abbandonate, argomentazioni respinte, digressioni e istruzioni non più pertinenti.

Per ripartire correttamente il lavoro, ciascun assistente deve conoscere, nella misura pertinente al proprio compito:

- stato effettivo dell'elaborazione;
- parti approvate;
- questioni ancora aperte;
- correzioni vincolanti;
- risorse disponibili;
- esigenze cognitive dello specifico esecutore.

Il contesto disponibile è più ampio di quello trasmesso. I tre assistenti mantengono quattro livelli di disponibilità, distinti dai livelli di navigazione ICM e dalla gerarchia di pertinenza.

| Livello | Contenuto | Uso |
|---|---|---|
| Scrivania | Istruzioni, passi, strumenti e porzioni dell’elaborato necessari ora | Già nel contesto attivo dell’esecutore |
| Riserva pronta | Documenti, ricerche e skill individuati e verificati per la fase imminente | Accesso immediato per riferimento, senza caricamento anticipato dell’intero contenuto |
| Fascicolo | Patrimonio integrale della singola pratica, compresi gli originali e le risultanze contrarie | Consultazione selettiva e autonoma |
| Biblioteca | Conoscenze, fonti esterne, precedenti professionali utilizzabili e metodi dello Studio | Approfondimento e acquisizione mirata |

La preparazione anticipata rende la risorsa reperibile. Prima di porgerla si verifica che sia ancora pertinente e aggiornata. L’esecutore può sempre tornare alle fonti integrali.

### M41. Dialogo cognitivo bidirezionale

L’esecutore interroga direttamente il Case Assistant per dati e fonti della pratica, lo Skill Assistant per metodi e strumenti e il Compliance Sentinel per verificare il perimetro di una correzione. Può ottenere:

- documenti ulteriori;
- estratti letterali;
- riferimenti;
- skill;
- conoscenze;
- precedenti elaborazioni;
- chiarimenti;
- ulteriori competenze.

Ciascun assistente fornisce le integrazioni pertinenti senza ritrasmettere il materiale già disponibile. Una correzione riferita all’atto resta nella pratica. Se può esprimere un criterio generale, lo Skill Assistant può proporlo alla Skill Factory nei limiti di M31. Solo l’avvocato decide se generalizzarlo.

L’esecutore conserva accesso diretto alle fonti e agli strumenti di ricerca. Il Source Validator e il Devil’s Advocate dispongono dell’inventario completo, possono ripartire dagli originali e formulano una prima valutazione indipendente dalla selezione e dalle conclusioni del redattore.

Non introdurre meccanismi di reiterazione improduttiva delle richieste.

### M42. Primato inderogabile della qualità

La qualità del risultato professionale deve essere sempre massima.

L'ottimizzazione del contesto, dei consumi, della latenza e dei costi costituisce un obiettivo subordinato alla qualità, mai un criterio che ne autorizzi il sacrificio.

La riduzione del contesto deve riguardare esclusivamente il materiale non necessario alla specifica elaborazione.

Nessuna informazione rilevante può essere arbitrariamente omessa, compressa o alterata.

Il testo approvato dall'avvocato e le fonti originali devono restare integralmente disponibili.

La dimensione ottimale del contesto non è predeterminata: può essere estremamente contenuta per una modifica circoscritta oppure assai ampia per un approfondimento complesso.

### M43. Economia dell'intero ciclo professionale

L'efficienza dell’assistenza informativa, metodologica e di conformità non può essere valutata attraverso il costo della singola richiesta.

Deve essere misurata sull'intero ciclo di elaborazione, considerando:

- centinaia di interazioni successive;
- accumulo della storia conversazionale;
- compattazioni;
- recupero delle informazioni perdute;
- reiterazione delle istruzioni;
- correzione degli errori contestuali;
- eventuale sostituzione del modello;
- pause e riprese dell'avvocato;
- durata e condizioni di utilizzazione della cache;
- consumo delle quote degli abbonamenti.

Confrontare il costo separato e congiunto dei tre assistenti con il lavoro cognitivo ed economico che consentono di evitare. Includere la preparazione anticipata rimasta inutilizzata, il tempo di attesa effettivo e le ricerche che l’esecutore ha dovuto ripetere personalmente.

In una conversazione append-only, il volume cumulativo del contesto ripresentato al modello cresce più che proporzionalmente al numero delle interazioni.

La gestione attiva e selettiva del contesto può ridurre tale fenomeno. L'entità del beneficio deve essere dimostrata sperimentalmente, considerando anche caching, compattazioni native, costi degli output e consumo di ciascuno dei tre assistenti.

### M44. Epoche cognitive e microsessioni

Approfondire il principio di Epoch-based Context Assembly, emerso dalle consultazioni indipendenti.

Il contesto dell'esecutore può essere organizzato in blocchi stabili per una determinata fase dell'elaborazione, con aggiornamenti incrementali e ricomposizione selettiva quando cambia l'oggetto dell'attività.

Distinguere:

A. Ricezione e comprensione di ogni richiesta dell'avvocato.

B. Aggiornamento dello stato corrente dell'elaborazione.

C. Ricomposizione del contesto esecutivo.

D. Eventuale apertura di una nuova sessione.

Tali operazioni non devono necessariamente coincidere.

Il ricevimento parallelo di ogni richiesta non implica la rigenerazione integrale del contesto. Un cambio di fonte può richiedere il solo Case Assistant, mentre un cambio di formato o procedura può richiedere il solo Skill Assistant. Una rettifica del mandato può richiedere il solo aggiornamento dei vincoli. La selettività riguarda il lavoro da ripetere dopo che tutti hanno ricevuto la richiesta.

Studiare:

- prefissi contestuali stabili;
- aggiornamenti incrementali;
- assemblaggio per epoche;
- microsessioni;
- interventi asincroni;
- soglie qualitative di ricomposizione;
- hook di handoff;
- hook PreCompact;
- meccanismi di ripresa degli harness esistenti;
- eventuali componenti Plannotator.

Non fissare arbitrariamente la durata delle epoche, la dimensione delle finestre contestuali o la frequenza degli aggiornamenti.

#### Ricomposizione e cambio di esecutore

Prendere come rischio da misurare il [deterioramento nelle conversazioni prolungate](https://arxiv.org/abs/2505.06120). Confrontare [ACM](https://arxiv.org/abs/2607.23809), [Scroll](https://arxiv.org/abs/2608.21690) e [Self-Context](https://arxiv.org/abs/2612.01681) per interrogazione, sostituzione selettiva e ricostruzione delle relazioni. Queste piste bibliografiche restano da qualificare sulle prove M63. Una sintesi di orientamento può essere rigenerata. Originale, citazione, prescrizione vigente e testo approvato si riaprono sulla propria fonte.

Al cambio di questione, prima di una compattazione o quando la revisione perde coerenza, verificare se basti reintegrare una fonte, sostituire una competenza, aggiornare il pacchetto o aprire una microsessione. Studiare, per ogni ambiente, eventi di inizio sessione, prima e dopo l’uso degli strumenti, prima della compattazione e alla chiusura. Verificare l’effettiva disponibilità dei singoli eventi. In loro assenza ricostruire lo stato dall’esterno. Valutare Plannotator per osservazioni circoscritte, conservando il legame con la revisione commentata.

Le opzioni proposte nei pareri comprendono testi approvati conservati in file separati, marcatori di sezioni protette, direttive attive in un file dedicato o riferimenti strutturali nel documento nativo. Preferire quest’ultima soluzione se il confronto puntuale è affidabile. I vincoli ancora efficaci e gli argomenti da non riproporre viaggiano con l’incarico, senza generare un registro indiscriminato. Al subentro il nuovo esecutore ricostruisce l’oggetto, indica la sezione modificabile, recupera l’originale e prosegue dalla prima operazione incompiuta. Una risposta plausibile ma riferita alla bozza sbagliata costituisce un errore critico.

### M45. Stato esterno alle sessioni

La continuità dell'elaborazione deve appartenere a R33, non alla finestra contestuale, alla memoria interna o alla sessione di uno specifico fornitore.

Lo stato necessario alla prosecuzione del lavoro deve essere accessibile, verificabile e ricostruibile indipendentemente dall'esecutore utilizzato.

Valutare un Working Context Package portabile, contenente o richiamando:

- obiettivo corrente;
- stato dell'elaborato;
- testo vigente;
- parti approvate;
- istruzioni ancora applicabili;
- questioni aperte;
- fonti e locator;
- competenze pertinenti;
- risultati specialistici già acquisiti.

Non affidare la conservazione del testo approvato o delle correzioni vincolanti alla sola memoria sintetica di un LLM.

### M46. Integrità delle parti approvate

Acquisire meccanismi deterministici idonei a impedire modifiche arbitrarie del testo approvato dall'avvocato.

Valutare:

- identificativi strutturali delle sezioni;
- hash delle parti approvate;
- confronto chirurgico delle versioni;
- verifica delle modifiche circoscritte;
- invalidazione selettiva dei locator;
- controllo delle regressioni.

Coordinare tali funzioni con le acquisizioni ArtCraft.

Non imporre necessariamente la suddivisione fisica dell'atto in numerosi file Markdown qualora le primitive documentali consentano di ottenere il medesimo risultato operando direttamente sul documento vigente.

### M47. Cambio dell'esecutore

Consentire la prosecuzione del medesimo lavoro attraverso sessioni, modelli e fornitori differenti, senza imporre all'avvocato la ricostruzione manuale del contesto.

Considerare il cambio dell'esecutore:

- per differenti competenze;
- per maggiore qualità del ragionamento;
- per migliore qualità redazionale;
- per verifica antagonista;
- per esaurimento delle quote di un abbonamento;
- per indisponibilità temporanea del fornitore.

Non presumere la portabilità integrale delle cache, della storia interna o degli stati di ragionamento proprietari.

La portabilità deve essere assicurata mediante lo stato professionale esterno.

### M48. Limiti della funzione di memoria

La conservazione delle informazioni necessarie alla prosecuzione del lavoro non deve essere trasformata in un sistema generalizzato di registrazione delle decisioni degli avvocati.

Il committente ha espressamente escluso la gestione proprietaria delle autorizzazioni e la conservazione generalizzata della storia delle proprie decisioni dalle esigenze di R33.

È invece pertinente la conservazione selettiva:

- dello stato corrente dell'elaborazione;
- delle istruzioni ancora vigenti;
- del testo approvato;
- delle determinazioni agentiche utili alla continuità;
- delle informazioni necessarie a evitare regressioni.

Non reintrodurre sotto altre denominazioni funzionalità già espressamente escluse.

## 6. Decision Tool e contraddittorio giuridico

Gemini Decisions e Jev come tool cognitivi invocabili dagli LLM, non solo router. Interfaccia neutra decide/assess/score, batch di proposizioni formulate dinamicamente, risposte strutturate con astensione/incertezza, calibrazione, correlazione errori e verifica originali. Distinguere microvalutazioni da giudizio giuridico o probabilità di vittoria. Fonti https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/ ; https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api?hl=it . API separata da abbonamento; prezzi/quote/SDK da riconfermare. Confrontare Gemini Decision, Jev e locali Clef/Laya/Decision router, embeddings, LLM; nessuna qualità equivalente dimostrata. Risorse obbligatorie mai escluse probabilisticamente.
L-MAD https://arxiv.org/abs/2607.09099 : miglioramenti fino a 8% riportati su legal textual entailment, over-deliberation drift; indipendenza iniziale, confronto mirato, fonti, dissenso irrisolto, nessun consenso forzato. L-MARS https://arxiv.org/abs/2509.00761 e https://github.com/boqiny/L-MARS : risultati riportati Citation F1 .13→.25, senza citazioni 34→13%, irraggiungibili <1% dopo Faith-Search; reperibilità non fedeltà; trasferibilità italiana non dimostrata, codice/licenze da ispezionare. Source Validator: esistenza, identificazione, fedeltà letterale, pertinenza, supporto, applicabilità; LegalQuants/ArtCraft per verifiche deterministiche. 

Prove comparative: stesso modello generativo con e senza tool, quesiti formulati autonomamente, batch, calibrazione, errori correlati, qualità finale e costo. Piste di ricerca: verificatori, reward models, discriminativi, active retrieval, composizione adattiva delle competenze. Nessuna equivalenza di qualità presunta.


## 7. Postazioni, server cognitivo, archiviazione e inferenza eventuale

Il finanziamento e l'acquisto del Mac Studio non sono dati acquisiti. Se sarà disponibile la configurazione prevista con 64 GB di memoria unificata, il Mac Studio potrà essere un acceleratore cognitivo quotidiano se giustificato dalle misure, non soltanto un computer di emergenza. Può assorbire elaborazioni ripetitive, ridurre consumi cloud, offrire trattamento locale e sostenere attività notturne. Non attendere il finanziamento per il kickstart Google.

| Livello | Funzione |
|---|---|
| L0 | Codice deterministico Rust/ArtCraft: parsing, hash, validazioni, conversioni, operazioni tipizzate |
| L1 | Modelli locali qualificati: OCR ove ML, trascrizioni, classificazione, estrazione di entità, embedding, retrieval, analisi preliminare, incarichi adeguati |
| L2 | Modelli remoti e servizi specialistici: ragionamento complesso, elaborazioni avanzate, confronto e revisione indipendente |

Il routing deve considerare qualità professionale, riservatezza, quote, latenza e costo. Non degradare silenziosamente la qualità per risparmiare token, non eludere limiti dei provider. Preferire L0 quando sufficiente, L1 per le attività qualificate, L2 quando necessario; escalation esplicita e continuità dello stato. Non vincolare permanentemente uno specialista a un livello o modello. Un agente può combinare più risorse durante un incarico. Tutti attingono allo stesso patrimonio della pratica, senza memorie concorrenti.

Candidati runtime: MLX/MLX-LM, oMLX, llama.cpp, alternative da qualificare. Modelli piccoli specializzati, intermedi, più grandi quantizzati, embedding, multimodali, Whisper/derivazioni. Non scegliere ora un modello preciso destinato a divenire obsoleto prima dell'acquisto. Misurare qualità italiana e giuridica, memoria reale di pesi e KV cache, contesto, concorrenza, throughput, energia, latenza e gestione dei carichi. Non dedurre la capacità effettiva dai soli GB di RAM. Eventuale elaborazione opportunistica sui MacBook quando collegati e inattivi, senza complicare la gestione. Verificare integrazioni ufficiali Google; se non disponibili, R33 orchestra separatamente i due ambienti.

Gembassy https://github.com/google-gemma/gembassy ; README blob a1043ca706f63441c49bb7182261d06d422ac123 verificato: Apache 2.0, Python>=3.11 nessuna dipendenza obbligatoria dichiarata, cinque ruoli su un Gemma 4 E4B caricato una volta, prompt/dati specifici e chat condivisa, PASS, turni sequenziali max60 token temperatura 0, azioni hardware deterministiche e read-back, gran parte sensori simulati, function calling nativo assente. Demo M5 Pro LiteRT 3,5–3,9 GB circa 1 s/risposta dichiarati, non benchmark legale. Skill drafting Gemini da manuale con approvazione, eseguito solo prompt locale, non Python generato. Backend LiteRT, MLX, Ollama, llama.cpp, LM Studio, vLLM, Transformers dichiarati. Priorità P0 estrazione adattatori, identità/modello condiviso, partecipazione selettiva e skill drafting; non adottare chat comune indiscriminata né sostituire revisioni obbligatorie con PASS. https://gemma.ai/deployment/hybrid-routing/ . Mac Studio 64 GB: confrontare LiteRT-LM, MLX/oMLX e llama.cpp, Gemma/Qwen/GLM/DeepSeek/GPT-OSS/Mistral/Nemotron secondo PCR-LAB italiano; no preclusione a compiti complessi; misurare prefill, KV cache, quantizzazione, thinking/template, concorrenza, latenza e qualità. Nessuna prova hardware eseguita.

Interfaccia professionale orientata all'ecosistema Apple. Confrontare prioritariamente OpenCode Rune, Hermes Desktop, MCP Apps e interfaccia Antigravity prima di dimensionare SwiftUI/AppKit; HTML interattivo per viste strutturate. Scrivania Studio (pratiche, comunicazioni, agenda, attività), scrivania pratica (Frame, fonti, conversazioni, questioni), area cognitiva (modelli, specialisti, incarichi, confronto). Mostrare le complessità tecniche solo quando servono. L'avvocato deve avere risultati e decisioni da assumere, non amministrare i runtime. Non obbligare alla replica di tutte le applicazioni Google o Craft.

Configurazioni di riferimento per il confronto economico, senza vincolo di acquisto dei singoli modelli: Mac Studio M5 Max (configurazione considerata 18 CPU/40 GPU, 64 GB memoria unificata, SSD 512 GB); due MacBook Air M5 (10 CPU/10 GPU, 32 GB, SSD 1 TB, 13,6 pollici); due monitor Philips 439P1/00 42,5 pollici 4K; UPS Eaton 5P1150IG2; due iPhone. Non assumere disponibilità commerciale o acquisto già verificati. Le due postazioni sono confermate indipendentemente dal finanziamento. Il server cognitivo resta autonomo. L'eventuale acceleratore è sostituibile e separato dal deposito. Nessun requisito di offline permanente prolungato; continuità degradata e copie indipendenti restano importanti. Nessun NAS aggiuntivo deliberato.

Sviluppo: GitHub, CI/GitHub Actions nei limiti disponibili, Codex Cloud, R33 · EXECUTOR, Drive documentazione. Solo dati sintetici o pubblici nel repository, che risulta pubblico. CHUWI è il Celeron J4100 con 8 GB RAM, distinto dal MiniPC N100; sviluppo in cloud. CHUWI non deve essere reinstallato o configurato ora. Eventuali login personali su postazioni correnti, solo quando indispensabili. Sviluppo cloud e ambiente professionale definitivo sono due questioni distinte.

### M01. Postazioni professionali

È confermata l'adozione di due MacBook quali postazioni professionali dei due avvocati, indipendentemente dalle ulteriori scelte infrastrutturali.

L'ambiente operativo deve privilegiare la qualità dell'esperienza d'uso, la semplicità, l'integrazione con l'ecosistema Apple e la continuità fra postazione fissa, lavoro in mobilità e smartphone.

Resta ferma la preferenza per un'interfaccia professionale nativa, ove lo sviluppo della stessa risulti effettivamente necessario.

### M02. Separazione delle funzioni infrastrutturali

Devono essere considerate indipendentemente tre funzioni:

- esecuzione dei servizi cognitivi e agentici;
- archiviazione locale dei documenti;
- inferenza locale dei modelli linguistici.

Non sussiste alcuna necessità di concentrare tali funzioni nel medesimo dispositivo.

### M03. Server cognitivo

Prevedere un nodo indipendente dalle postazioni professionali, destinato a ospitare i servizi cognitivi, gli eventuali runtime, gli indici, i connettori, la memoria operativa e le automazioni.

Il mini-PC Intel N100 con 32 GB di RAM già disponibile costituisce una possibile piattaforma di sperimentazione, senza che ciò comporti necessariamente la sua individuazione quale macchina definitiva.

Dimensionare l'infrastruttura sulla base delle esigenze effettive dei servizi selezionati.

### M04. NAS eventuale

Il NAS non costituisce più un presupposto necessario della configurazione iniziale.

Google Drive rimane il deposito documentale canonico.

L'introduzione di un NAS sarà valutata autonomamente qualora emergano esigenze concrete di archiviazione locale, capacità, prestazioni, disponibilità offline o protezione dei dati.

Deve comunque essere assicurata una strategia indipendente di backup e ripristino delle informazioni essenziali, senza presumere che questa richieda necessariamente un NAS.

#### Dimensionamento condizionato all’effettiva esigenza di deposito locale

Confrontare, qualora si apra l’opzione NAS, cinque ipotesi distinte: NAS commerciale potenziato che ospita anche servizi, NAS e mini-PC separati, server espandibile TrueNAS, nodo NixOS con NAS indipendente, infrastruttura modulare predisposta per un futuro acceleratore. Nelle prime due distinguere il costo del fermo simultaneo di documenti e servizi. Per ciascuna misurare capacità utile dopo ridondanza alle soglie di 2, 4, 8 e 16 TB, copie esterne, memoria, energia, rumore, rete, autonomia elettrica e sostituibilità dei dischi.

I confronti ricevuti fra 500 e 4.000 euro e l’ipotesi di circa 3.050 euro IVA compresa per un sistema integrato con TrueNAS e piattaforma N5 Pro rispondono a un presupposto di archiviazione locale. Restano scenari di sensibilità, senza prezzo convalidato o acquisto deliberato. Per la configurazione iniziale la domanda rilevante è quanto occorra per servizi e indici, senza imputare loro il costo dell’intero archivio.

### M05. Inferenza locale eventuale

L'inferenza locale non costituisce un requisito della configurazione iniziale.

L'acquisizione di un Mac Studio deve essere subordinata alla dimostrazione della sua effettiva utilità per R33.

Qualora emergano esigenze di inferenza locale, confrontare autonomamente:

- Mac Studio e architetture Apple Silicon;
- sistemi NVIDIA;
- piattaforme AMD Ryzen AI Max;
- mini-PC ad alta capacità di memoria condivisa;
- eventuali soluzioni dedicate all'inferenza.

Valutare prestazioni effettive, capacità di memoria, qualità dei modelli utilizzabili, consumi, semplicità operativa, costi e risparmio rispetto all'inferenza cloud.

Non assumere l'inferenza locale quale obiettivo in sé.

### M10. Candidati infrastrutturali

Consolidare la ricognizione relativa a:

- Debian;
- Ubuntu Server;
- NixOS;
- Fedora bootc e uCore;
- openSUSE MicroOS;
- Kairos;
- Proxmox;
- UmbrelOS;
- TrueNAS;
- ZimaOS e CasaOS;
- GEAK OS;
- FygoOS;
- BuckyOS;
- ulteriori piattaforme già individuate.

Il confronto deve essere condotto tenendo conto del mutato perimetro infrastrutturale: il server cognitivo non è necessariamente un NAS e non deve necessariamente eseguire inferenza locale.

### M11. NixOS e infrastruttura dichiarativa

Approfondire:

- configurazione dichiarativa;
- Flakes;
- Disko;
- immagini riproducibili;
- aggiornamenti atomici;
- rollback;
- systemd-repart e systemd-sysupdate;
- MicroVM;
- Thymis;
- ricostruzione dell'infrastruttura su hardware sostitutivo.

Considerare la particolare utilità della configurazione dichiarativa qualora l'amministrazione tecnica venga prevalentemente affidata agli agenti.

Confrontare tale impostazione con una distribuzione Debian minimale, Docker Compose e servizi systemd, evitando di introdurre complessità non giustificate.

La scelta deve essere fondata anche su prove effettive di installazione, aggiornamento, ripristino e manutenzione.

#### Nodo riproducibile e amministrazione quotidiana

Confrontare il ripristino di Debian con systemd e Compose con un’immagine dichiarativa NixOS. Per NixOS esaminare Flakes, Disko, image-based-appliance.nix, systemd-repart e systemd-sysupdate, aggiornamenti reversibili, MicroVM e amministrazione Thymis. Verificare separatamente il tempo necessario al tecnico per costruire l’immagine e quello necessario all’avvocato per tornare operativo su un nodo sostitutivo. Il ripristino del software deve includere una prova distinta di recupero dei dati e dei collegamenti.

Alternative da valutare per funzione: Fedora bootc e uCore, MicroOS, Kairos e Ubuntu Core per gestione a immagini e aggiornamenti. Talos e Flatcar richiedono un vantaggio concreto rispetto alla gestione di un solo nodo. TrueNAS e OpenMediaVault diventano pertinenti se prevale il bisogno di archiviazione. CasaOS, ZimaOS e le altre piattaforme applicative sono termini di confronto per installazione e semplicità. Documentare quali attività di installazione, monitoraggio, aggiornamento e ripristino restano a carico dello Studio.

### M12. UmbrelOS 2.1

Qualificare UmbrelOS non soltanto come sistema NAS, ma quale possibile piattaforma cognitiva integrata.

Approfondire:

- MCP nativo;
- collegamento di agenti locali e remoti;
- App Center;
- applicazioni containerizzate;
- macchine virtuali;
- ricerca universale;
- OCR;
- ricerca semantica multimodale;
- indicizzazione delle registrazioni audio;
- ricerca nei filmati;
- riferimenti temporali ai contenuti audiovisivi;
- editing documentale;
- backup e Rewind;
- accesso desktop e mobile;
- possibilità di ospitare componenti R33 indipendenti.

Verificare se le funzioni di ricerca e indicizzazione siano accessibili programmaticamente, e non soltanto attraverso l'interfaccia grafica.

La trascrizione della dimostrazione di UmbrelOS 2.1 Beta 2 costituisce materiale di ricognizione, non prova indipendente del funzionamento delle singole funzionalità.

La licenza PolyForm Noncommercial costituisce una criticità sostanziale per l'utilizzazione professionale. Non adottare la piattaforma in produzione in assenza di condizioni che consentano tale utilizzazione.

Qualificare separatamente l'acquisibilità delle eventuali componenti soggette a licenze differenti.

#### Verifica della piattaforma integrata

La dimostrazione relativa alla beta di UmbrelOS suggerisce quattro prove indipendenti. La ricerca deve restituire un riferimento stabile anche per OCR, immagini o fotogrammi. La modifica di un PDF deve lasciare accessibile l’originale. Un’applicazione o una macchina virtuale deve esporre soltanto il perimetro documentale pertinente. Il recupero tramite Rewind deve essere confrontato con una copia indipendente dopo perdita dell’intero nodo. Verificare ripetibilità tramite interfacce ufficiali, mobilità e separazione fra utenti. ZFS, RAID e ripristino di versioni sul medesimo dispositivo non esauriscono il requisito di recupero indipendente.

### M13. GEAK OS e UGREEN UGOS

Considerare GEAK OS quale termine di confronto per la semplicità della gestione documentale intelligente e delle applicazioni self-hosted.

Esaminare l'evoluzione agentica di UGOS, con particolare riferimento a:

- Uliya;
- Expert Agents;
- Model Manager;
- SkillHub;
- Skill Creation Tool;
- interfacce CLI;
- integrazione di Google Drive;
- integrazione di OpenClaw e Hermes;
- applicazioni Docker;
- componenti Rust e MCP del progetto ugos-cli.

Distinguere le funzionalità già disponibili dalle funzionalità annunciate.

Non presumere l'acquisizione dell'intero ecosistema proprietario né l'acquisto del relativo hardware.

## 8. Abbonamenti, API, G0 e riservatezza

Le sette responsabilità logiche (Agent, Task, Context, Memory, Workspace, Model Router, Policy) non implicano sette motori proprietari. Un solo coordinatore operativo deterministico, richiesta originale simultaneamente disponibile allo specialista esecutore, al Case Assistant, allo Skill Assistant e al Compliance Sentinel e pianificazione articolata solo quando occorre, Case Director professionale temporaneo, organico permanente indipendente dal modello; nessun Act Director separato. Antigravity è primo candidato operativo, non vincolo architetturale. Principio: quality-first, deterministic coordination, hybrid cognition, subscription-aware, runtime-agnostic. Confrontare Antigravity SDK dominante, Strands AI Functions dominante, kernel derivato da Orkestra e LangGraph con deleghe. Non sovrapporre tutti gli orchestratori.

Abbonamenti qualificati preferiti per lavoro professionale ad alto consumo; API ammesse per orchestrazione e dove convenienti, locale ove qualificato, codice deterministico per attività non cognitive. Ordine di grandezza infrastrutturale 10–20 EUR/USD mensili accettabile, 100 EUR da valutare, non tetti né autorizzazione di spesa. La simulazione di 2500 interventi, 6,7M input e 1,28M output è ipotetica e da ricalcolare sulle singole righe e sulla fatturazione effettiva; non duplicare lettura dei fascicoli nel coordinatore. Qualità inderogabile e no downgrade silenzioso per quote. DPA per specifico servizio, non per marchio; ZDR e residenza UE non preclusioni assolute, pseudonimizzazione non anonimizzazione. Gateway Enterprise a consumo, non quota abbonamento; SDK cloud API/Cloud, non OAuth personale; CLI/ACP ufficiali per deleghe conformi, mai proxy inferenziale o riuso improprio OAuth. Workspace Standard e Expanded Access distinti da AI Pro/Ultra personali. Test sintetici/pubblici, dati professionali solo dopo qualificazione. Nessuna spesa senza autorizzazione. Impegno Matteini non superiore a R30, preferibilmente inferiore, salvi vincoli amministrativi e contrattuali.

Obiettivo: qualificare l'utilizzazione ufficiale delle quote comprese negli abbonamenti effettivamente utilizzabili per sviluppo e regime professionale. Distinguere accesso interattivo, CLI/SDK, API, piano e billing. Un test consumer non dimostra equivalenza business. G0 resta prioritario e parallelo al kickstart Google e alle acquisizioni; non fermare gli altri filoni quando manca un'autenticazione.

| Provider | Canale da qualificare |
|---|---|
| OpenAI | Codex App Server, Sign in with ChatGPT, account/read e rate limits secondo versione |
| Google | Antigravity CLI, ACP, autenticazione ufficiale; Gemini Agent/Notebook/Enterprise secondo piano |
| Anthropic | Claude Code CLI, Agent SDK, Team/crediti inclusi secondo condizioni |
| xAI | Grok Build, ove utile e consentito |
| Altri | OpenCodeGo, eventuali adapter API autorizzati; GLM business/DPA da verificare |
| Locali | Runtime su acceleratore eventuale, previa prova di convenienza |

Procedura per ogni provider: verificare documentazione ufficiale e condizioni d'uso, binario e protocollo effettivi, login ufficiale personale, piano, modello realmente servito, prompt sintetico minimo, streaming, cancel, ripresa, quota T0/T1 ove visibile, eventuale addebito separato e restrizioni. Durante una prova specificamente dedicata alla quota di abbonamento, escludere fallback a consumo; rimuovere variabili API dall'ambiente di prova e controllare anche la configurazione reale di billing. Quota invariata dopo un prompt non prova zero addebiti (granularità e ritardi). Registrare NON OSSERVABILE quando necessario. Mai segreti in repository o log, mai estrazione token o condivisione credenziali, mai bypass di limiti o termini. Richiedere all'avvocato solo login o acquisto indispensabile, con passaggi minimi, non comandi di compilazione o amministrazione di macchine.

Riferimenti da verificare: https://learn.chatgpt.com/cookbook/articles/sign-in-with-chatgpt ; https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan ; https://code.claude.com/docs/en/legal-and-compliance ; https://antigravity.google/docs/faq/ ; https://x.ai/news/grok-build-cli .

Il titolare vuole separare l'ambiente di sviluppo dal lavoro professionale attualmente in corso; il costo della confusione fra ambienti supera qualche decina di euro di abbonamento. Gli account, abbonamenti, progetti e conversazioni attuali devono continuare invariati sino al collaudo del nuovo ambiente. Nessuna cancellazione automatica, nessuna migrazione di DOT o conversazioni senza verificarne continuità e portabilità. Utilizzare l'account di sperimentazione del CANTIERE separatamente dall'organizzazione professionale pcr.legal. L'indirizzo istituzionale esiste già come account Google ordinario e casella presso il fornitore di posta; verificare l'organizzazione Workspace in console, utilizzare un amministratore distinto se necessario. Identità individuali carlo@pcr.legal e federica@pcr.legal da confermare; nessuna credenziale condivisa. Preservare la posta e i contenuti. Non presumere portabilità automatica delle conversazioni.

La preferenza è sperimentare con formule professionali quando corrispondono al regime definitivo, evitando inutili prove consumer non equivalenti; mantenere consumer quando ha utilità autonoma di sviluppo, es. Antigravity. Budget indicativo circa 60 euro/mese aggiuntivi, non tetto rigido; 60 euro sono diversi da 200 euro. Fasce proposte: fino a 60 ragionevole, 60–100 con utilità concreta, oltre 100 motivazione specifica. Nessun acquisto autonomo da parte degli agenti. Il titolare acquista personalmente dopo indicazione di costo, piano, ragione e passaggi minimi; non procrastinare senza motivo.

| Prodotto | Indicazione maturata (da verificare al checkout) |
|---|---|
| Workspace Business Starter | 8,10 EUR/mese flessibile, 1 licenza; ipotesi iniziale economica |
| Workspace Business Standard | 16,20 EUR/mese flessibile, 1 licenza; opzione per Notebook e Agent nelle app, se effettivamente abilitati |
| Workspace Business Plus | 25,30 EUR/mese flessibile per utente, due utenti 50,60; annuale 42,20 complessivi/mese; previsto negli allegati finanziati, da attivare al regime secondo vincoli |
| ChatGPT Business | proposta 1 licenza circa 25 USD/mese, dominio professionale, verificare eleggibilità e prezzo EUR/IVA |
| Google AI Pro | circa 22 EUR/mese, avv.pignata@gmail.com, se non già attivo, per Antigravity e sviluppo |
| Claude Team | proposta differita; due Standard circa 50 USD/mese secondo ricerca, verificare minimi, crediti e condizioni |
| Gemini Enterprise | differito finché utilità e quote non dimostrate |

La configurazione di prova parte da Business Starter, senza assumere costi ulteriori o modifiche della posta. Verificare disponibilità e condizioni prima di valutare un passaggio. Scenario alternativo di confronto: Standard + ChatGPT Business + Google AI Pro, circa 63 EUR/mese indicativi, senza altri acquisti. Non risulta accertato che le nuove sottoscrizioni siano state attivate. Le cifre sono stime e prezzi riportati in una ricerca precedente, non preventivi certi; verificare cambio, IVA, regione, sconti e rinnovi. Per Workspace verificare su https://admin.google.com/ se l'organizzazione esiste già; non duplicarla. La precedente ricerca indicava che non è normalmente possibile combinare Starter e Plus nella stessa organizzazione Business, salvo accordi specifici: partire con una sola licenza e cambiare edizione al regime, da verificare. Business Starter dispone già di condizioni professionali, Plus aggiunge controlli; nessuna edizione determina da sola la conformità GDPR. Non cambiare record MX: studio@pcr.legal è già operativo presso l'attuale fornitore e Cloudflare gestisce il dominio. Verifica dominio separata dalla migrazione della posta.

La ricerca ha segnalato che le normali Data Regions Workspace non si applicano automaticamente a Gemini Notebook; Notebook for business ha disciplina regionale separata e opzioni UE da verificare. Non attribuire a Workspace Plus garanzie di residenza, elaborazione o trasferimento per Notebook senza verifica specifica. Prima di trattare dati reali: CDPA/DPA, ruoli e subresponsabili, addestramento, conservazione, cancellazione, trasferimenti, residenza effettiva, accessi, sicurezza, GDPR, segreto professionale, Vault ove pertinente e condizioni specifiche di ciascun modello/esecutore. Le future funzioni annunciate non sono già disponibili. Usare esclusivamente materiali sintetici per prove CANTIERE. La ricerca ha inoltre riportato crediti Antigravity Enterprise Standard 10 USD e Plus 15 USD mensili per licenza, con quote settimanali e configurazione billing: non acquistare Enterprise soltanto per questi crediti senza verifica.

Per la simulazione infrastrutturale, le otto righe di attività del prospetto fornito sommano 2.500 interventi, 6,7 milioni di token input e 1,28 milioni output. I costi riportati sono ipotetici e vanno verificati su prezzi, thinking, caching, strumenti, cronologia e retry. Non usare il costo del coordinatore come stima del lavoro professionale. Separare le fatture e le misure; API infrastrutturali 10–20 EUR/USD mensili ordine accettabile, 100 da valutare. Nessuna autorizzazione automatica di spesa.

### M08. Provider e abbonamenti

Approfondire l'utilizzazione coordinata delle capacità disponibili attraverso:

- Google AI Pro e Google Workspace;
- ChatGPT e Codex;
- Claude e Claude Code;
- Antigravity;
- OpenCode e OpenCodeGo;
- ulteriori provider frontier già oggetto di qualificazione.

Considerare la possibilità di differenziare i modelli in relazione alla natura dell'incarico, alla qualità delle risposte, alle competenze richieste e alle capacità disponibili negli abbonamenti.

Non identificare rigidamente un agente con uno specifico modello.

#### Sostenibilità dell’orchestrazione

La simulazione infrastrutturale di DELIRI utilizza un costo medio ipotetico di 1,50 euro per milione di token. Ai carichi mensili di 4, 8, 16, 40 e 80 milioni corrispondono rispettivamente 6, 12, 24, 60 e 120 euro. Non sono tariffe verificate. La quota trasferita al locale riduce in proporzione soltanto la parte effettivamente a consumo, a parità di composizione.

| Quota trasferita | 8 milioni | 16 milioni | 40 milioni |
|---|---:|---:|---:|
| 0% | 12 € | 24 € | 60 € |
| 25% | 9 € | 18 € | 45 € |
| 50% | 6 € | 12 € | 30 € |
| 75% | 3 € | 6 € | 15 € |
| 90% | 1,20 € | 2,40 € | 6 € |

Se un canone resta invariato, liberare quota può aumentare la capacità di lavoro ma non costituisce un risparmio di cassa. Per l’acceleratore valutare il costo incrementale netto rispetto alla macchina necessaria in ogni caso. Dal risparmio mensile effettivo dedurre energia, gestione, copie aggiuntive e verifiche umane. Se il saldo è nullo o negativo non esiste un tempo di recupero economico attraverso i soli token. Considerare separatamente riservatezza, continuità in caso di indisponibilità e capacità aggiuntiva.

Confrontare per canale Google Workspace, Google AI Pro, Gemini Enterprise e gateway, accesso interattivo, SDK, CLI e intermediari con le stesse domande. Verificare piano minimo, posti, durata, eventuali limiti condivisi, possibilità di invocazione automatica e trattamento dei dati. Non ricavare le condizioni di una CLI da quelle dell’app né estendere il DPA da un prodotto all’altro.

### M09. Qualificazione G0

#### Abilitazioni da distinguere in Antigravity

La [documentazione dei modelli](https://antigravity.google/docs/models/) contempla Orchestrator per Google AI Pro a pagamento e per le prove idonee legate a dispositivi premium, oltre agli altri piani indicati da Google. Nell’app si possono distinguere pianificazione ed esecuzione e regolarne i livelli di ragionamento. [Swarm](https://antigravity.google/docs/swarm/) è in anteprima su tutti i piani con possibili limiti amministrativi. Il gruppo condivide una bacheca e ciascun partecipante incide sulla quota. Non dedurre da queste due disponibilità che le funzioni siano cumulabili nello stesso flusso o esposte allo stesso modo nell’SDK.

Sul profilo designato rilevare piano, selettori effettivi, modelli attribuiti, quota prima e dopo e disponibilità di esportazione. Confrontare lo stesso incarico in sessione singola, con Orchestrator e con Swarm. Nella terza prova distinguere ricerca e redazione, demandare la supervisione professionale al Case Director quando occorre e isolare le due verifiche iniziali. Se la bacheca è visibile a tutti, avviare i verificatori in sessioni distinte. Ripetere fuori da Antigravity con gli stessi riferimenti. Una funzione disponibile a schermo non dimostra l’automazione né il titolo al trattamento professionale.

Verificare, per ogni fornitore e piano:

- capacità effettivamente comprese nell'abbonamento;
- limiti di utilizzo;
- modalità ufficiali di invocazione;
- disponibilità di CLI, SDK, API e protocolli di integrazione;
- ammissibilità della delegazione automatizzata;
- ammissibilità delle sessioni non presidiate;
- condizioni applicabili al trattamento dei dati;
- disponibilità e perimetro del Data Processing Agreement;
- eventuali costi aggiuntivi.

Distinguere rigorosamente la possibilità tecnica di invocare un esecutore dalla liceità contrattuale della relativa modalità di utilizzo.

Non presumere che un wrapper di una CLI ufficiale possa automaticamente utilizzare un abbonamento senza ulteriori limitazioni.

La localizzazione europea dei dati non costituisce, di per sé, un requisito inderogabile. Devono essere verificati gli obblighi applicabili in materia di trattamento, riservatezza, trasferimento dei dati e segreto professionale.

Non assumere impegni economici senza autorizzazione del committente.

## 9. Frame, Archive e Workspace della pratica

Il Frame resta la componente professionale distintiva del progetto, ma la sua implementazione autonoma è differita. Il kickstart può sperimentarne le funzioni mediante Notebook e rappresentazioni interattive su dati sintetici. L'harness deve essere predisposto fin dall'inizio a lavorare con il futuro Frame, senza anticiparne lo sviluppo completo.

Il Frame dovrà offrire una rappresentazione completa JSON, con vista HTML/app interattiva ordinaria, non un mero riepilogo o una modalità riservata all'udienza. Deve consentire a umani e agenti di navigare, consultare e lavorare sul patrimonio della pratica. Dimensioni: soggetti, cronologia, documenti, evidenze, allegazioni, fatti, questioni, argomentazioni, strategie, atti e paragrafi, note, incarichi, scadenze. Collegamenti reciproci, riferimenti stabili e doppio collegamento locale/remoto quando utile. Da un paragrafo dell'atto si risale a tesi, questione, allegazioni, evidenze e fonti; da un fatto si risale all'originale e alle elaborazioni che ne dipendono.

| Ambiente | Responsabilità |
|---|---|
| Archive | Originali, provenienza, hash, acquisizioni e versioni immutabili |
| Workspace della pratica | Bozze, proposte, analisi, lavori in corso |
| Frame | Rappresentazione strutturata canonica della pratica |
| Company Brain | Patrimonio professionale comune |
| Conversazioni | Elaborazioni e interazioni cognitive, non memorie concorrenti |

Distinguere fatto documentato, allegazione, citazione testuale, parafrasi e inferenza. Locator Engine: identità dell'originale `archive_sha256`, percorso strutturale, testo verbatim esatto, hash della porzione, versione; verificare la corrispondenza reale. Un hash da solo non prova l'interpretazione o la dipendenza causale. Sopravvenienze: invalidazione selettiva delle elaborazioni dipendenti, senza rigenerazione indiscriminata della pratica né modifica silenziosa del testo approvato. L'originale resta integro.

L'autorità fisica JSON/SQLite non è definitivamente deliberata. Preferenza tecnica: unica autorità transazionale e rappresentazione JSON completa e aggiornata, senza due archivi indipendenti sincronizzati. Conservare l'obiettivo del Frame JSON/HTML; non trasformarlo senza deliberazione in mero export occasionale. Contratti minimi ora, decisione fisica quando riprende il Frame. Notebook Sites può servire per prototipi e apprendimento della UX, non è già il Frame proprietario.


## 10. Motori documentali e integrazioni forensi

#### Scrivania OpenCode Rune e perimetro di acquisizione

Le quattro varianti della scrivania sono A, personalizzazione OpenCode Rune, B, applicazione R33 sul motore Rune, C, acquisizione delle sole librerie senza interfaccia e D, composizione selettiva di Hermes, Rune, ArtCraft e viste adattive. Le lettere hanno valore locale a questo confronto. La D è l’ipotesi composita da verificare. A costituisce il primo confronto eseguibile. C procede per libreria, B resta subordinata a una lacuna documentata. Hermes Desktop da solo e le superfici già disponibili sono termini di confronto indipendenti.

Nella D provare anzitutto una sola pendenza. Il servizio residente segnala l’incarico, la superficie Rune apre la fonte, ArtCraft risolve la posizione e produce il confronto. Il secondo esecutore riceve la stessa base. Eliminare a turno il servizio, il pannello e la vista generativa. Misurare quali funzioni si perdono, gli interventi manuali, i tempi, la memoria dei processi, la portabilità, l’accessibilità, le dipendenze da mantenere e lo sviluppo residuo per rilascio. Se due interfacce impongono riconciliazioni manuali, scegliere quella che copre da sola il lavoro qualificato.

L’[applicazione](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713) e il [motore Rune](https://github.com/anomalyco/rune/tree/b443c77ec957f0b401152e629067f7f82e307930) hanno cicli di rilascio distinti. Per riprodurre le dipendenze dell’applicazione usare [la revisione del motore fissata dal manifest](https://github.com/anomalyco/rune/tree/d1bc8097ac0fc9231a1e20c6ba032f9107046232). Una prova sul ramo corrente di Rune vale come confronto di aggiornamento. Il motore fornisce disegno, testo, disposizione degli elementi e interazione. La scrivania OpenCode aggiunge un modello di lavoro pensato per progetti di sviluppo e sessioni col proprio server. Queste due scelte sono separabili.

| Modulo e sorgenti | Confine accertato | Impiego in R33 e lavoro residuo |
|---|---|---|
| [opencode-kernel](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-kernel) | Stato per finestra, sovrapposizioni, ciclo degli elementi e registro dei comandi | Ospitare pannelli e comandi L0. Il pianificatore grafico non governa la durata degli incarichi |
| [opencode-runtime](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-runtime) | Bozze, contesto dei file, finestre e macchine di stato. Il modulo idle richiama Rune | Trasferire le transizioni utili alla scrivania. L’assenza di widget non rende la libreria indipendente dal motore |
| [opencode-kit](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-kit) | Client HTTP, SSE e WebSocket, sessioni e trascrizioni OpenCode | Adattatore per OpenCode. Tradurre gli eventi e mantenere esterni identità, incarico e stato portabile. Non presupporre che Antigravity esponga lo stesso protocollo |
| [opencode-servers](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-servers) | Registro, raggiungibilità, schede e migrazione delle impostazioni | Mostrare disponibilità dei canali. Non dedurre da una connessione attiva modello, abbonamento, quota o idoneità professionale |
| [opencode-storage](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-storage) | SQLite nativo con stato in memoria e scrittura differita, localStorage e IndexedDB sul web | Ripristinare la disposizione e le bozze locali. Verificare sempre la revisione esterna alla riapertura. Nessuna seconda autorità documentale |
| [opencode-search](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-search) | Ricerca esatta o normalizzata, intervalli UTF-8, percorsi e ordinamento di risultati per sessione | Acquisita in laboratorio. Cercare nelle viste estratte da ArtCraft tenendo fuori dal motore identificativi, revisioni e coordinate di provenienza. Escludere limiti per sessione dall’inventario delle prove |
| [session-view](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/session-view) | Cronologia virtualizzata legata a Transcript di opencode-kit, con citazioni, segnalazioni e compattazione | Utile per conversazioni lunghe. Confrontare una proiezione degli eventi R33 con una vista autonoma. Verificare primo messaggio, recupero pagine e salti ai passi dopo una riapertura |
| [rune-parts](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/rune-parts) | Grammatica, catalogo e controllo di schede separabili dal disegno | Parser e controllore acquisiti senza la funzione grafica view. Una scheda può indicare questione, fonte e riserva. Una struttura valida non attesta la verità del contenuto |
| [rune-drive](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/rune-drive) | Simulazione di tastiera e puntatore, ispezione dell’albero e immagini fuori schermo | Candidato ai test automatici della scrivania, senza relazione con Google Drive. Integrare controlli sul testo e sull’identità del documento oltre alla resa grafica |
| [office-preview](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/office-preview) | Anteprima di sola lettura DOCX, XLSX e PPTX mediante BetterOffice e Vello nel motore Office separato | Confrontare con ArtCraft su note, revisioni, tabelle, caratteri e paginazione. Conservare ArtCraft per coordinate e trasformazioni. Non dedurre capacità di modifica dalle dipendenze di editing |
| [office-protocol](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/office-protocol) | Protocollo versione 1 su flussi standard, JSON e dati binari, con percorso GPU specifico per piattaforma | Acquisito il trasporto in laboratorio. Utile come riferimento per un processo di anteprima sostituibile. PDF richiede un lettore distinto. Verificare versione e comportamento a interruzione |
| [browser-pane](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/browser-pane) | Client per processo CEF separato, con trasferimento delle immagini tramite IOSurface su Mac | Rinviare l’incorporazione finché il browser ordinario e i connettori coprono la ricerca. Misurare il costo complessivo includendo il processo separato |
| [hex-client](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/hex-client) | Interfaccia di cattura e trascrizione verso un’istanza Hex, con risultati parziali e finali | Confrontare con dettatura di sistema e trascrizione locale. Accertare destinazione dell’audio e trattamento. In R33 la conferma della dettatura lascia il testo modificabile e l’invio resta distinto |
| [opencode-plugin-runtime](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-plugin-runtime) | Esecuzione JavaScript PsychoScript, risorse, lavoratori e contratti fra istanze. Le funzioni possono decadere al ricaricamento | Provare il pannello nel processo ospitante. Ripristinare collegamenti e rifiutare risposte obsolete dopo un ricaricamento. Evitare di importare il runtime per il solo schema |
| [opencode-plugin-spec](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-plugin-spec) | Contratto 1.19 indipendente dal motore, 43 servizi, 19 tipi di contributo e 54 nodi grafici nel JSON esaminato | Prima via di personalizzazione. Verificare le capacità realmente offerte, anche quando una versione minore più recente viene accettata con avviso. Il generatore dipende anche dagli artefatti nella directory plugins |

**Ciclo della pratica.** Nei [moduli funzionali](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713/features), projects gestisce aperture e percorsi locali o remoti. R33 deve associare la pratica mediante un identificativo stabile anche quando cambia la cartella. history e restore offrono navigazione, biforcazione, ripristino di schede e bozze. Un riavvolgimento della conversazione non annulla una modifica remota. subagents visualizza attività e risposte. Il Company Brain fornisce le identità portabili e il coordinatore conserva lo stato dell’incarico oltre la durata della finestra.

annotations offre citazioni e commenti di riga. review distingue modifiche Git, di ramo o di turno. Per gli atti occorre legare ogni annotazione a fonte, revisione, parte strutturale e passo letterale. Il confronto deve distinguere aggiunta, espunzione e semplice variazione di formato anche in nota. files e find servono rispettivamente per l’albero delle risorse e la trascrizione visibile. Nessuno dei due garantisce la lettura esaustiva delle produzioni. dictation può concludere e inviare quando si preme Invio durante l’ascolto. Questo comportamento va disaccoppiato nella scrivania professionale.

inbox mantiene una coda di messaggi con riconciliazione e nuovi tentativi. notifications segnala domande, richieste e completamenti. La coda dell’avvocato va costruita sugli incarichi effettivamente aperti. Vietato trasferire i tentativi automatici dei messaggi a PEC o depositi di esito incerto. mcp gestisce collegamenti e accessi ai server. Il contributo mcpTool espone invece strumenti dal client. Tenere distinte le due direzioni e verificare la singola lettura col risolutore R33.

**Prima prova di estensione.** Dal [contratto](https://github.com/anomalyco/opencode-rune/blob/2f3114d433a17e55a5221431f8d2b3cc1d746713/crates/opencode-plugin-spec/contract.json) usare panel per le pendenze, command per aprire la fonte e fileViewer per il documento. Sessions e Timeline consentono di riferire il passaggio al contesto di lavoro. Comments registra la nota visuale, mentre la relazione probatoria rimane nel nucleo. Il Case Assistant alimenta i riferimenti, lo Skill Assistant seleziona gli strumenti, il Compliance Sentinel richiama i vincoli, lo specialista riceve l’originale. Il medesimo incarico deve aprirsi con un esecutore esterno senza simulare una sessione OpenCode per conservarne l’identità. Una compatibilità solo nominale del contratto non supera questa prova.

#### Licenze, dipendenze e piattaforme

I file [LICENSE di OpenCode Rune](https://github.com/anomalyco/opencode-rune/blob/2f3114d433a17e55a5221431f8d2b3cc1d746713/LICENSE) e [LICENSE di Rune](https://github.com/anomalyco/rune/blob/d1bc8097ac0fc9231a1e20c6ba032f9107046232/LICENSE) riportano MIT. I quindici manifest esaminati indicano MIT direttamente o per eredità. Conservare il testo e l’avviso di copyright nelle copie e nelle porzioni sostanziali secondo la [licenza MIT](https://opensource.org/license/mit). Per le provenienze Git distinte sono stati esaminati [PsychoScript](https://github.com/anomalyco/psychoscript/blob/4afd35dcbc47fad83a18cbe259e9de957f16a6f7/LICENSE), MIT, [BetterOffice](https://github.com/openooxml/betteroffice/blob/ed0a3cea5bd24119c4f2e144a978849177e06fcd/LICENSE), Apache 2.0, e [y-crdt](https://github.com/openooxml/y-crdt/blob/e785c00611ebce79ece115defa25295982cac165/LICENSE), MIT. Le librerie incorporate in Rune conservano condizioni proprie, fra cui Apache 2.0 per winit e BSD-3-Clause per rune-tiny-skia-path.

L’[inventario per pacchetto e versione](../discovery/evidence/r33-rune/licenze.csv) distingue il blocco principale A, Office O, browser B e Rune autonomo R. Le prime tre risoluzioni comprendono 902 voci distinte per nome, versione e origine, di cui 766 di registro. Includendo Rune autonomo le voci sono 1.122 e quelle di registro 895. Gli archivi di registro sono stati confrontati con SHA-256 prima della lettura della licenza dichiarata. Per i moduli locali e Git è indicata la directory del manifest o il riferimento alla licenza. La colonna isolated individua le 38 voci del banco escluso il programma di prova, ossia tre componenti e 35 dipendenze esterne.

I tre moduli isolati non includono pacchetti esclusivamente MPL. Nel blocco principale 14 voci dichiarano MPL-2.0. Fra queste figurano spellbook, cssparser e componenti Symphonia. In caso di distribuzione occorre individuare i file coperti, incluse le modifiche, e assicurare disponibilità dei sorgenti e avvisi secondo la [MPL](https://www.mozilla.org/en-US/MPL/2.0/FAQ/). Per [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) verificare copie della licenza, avvisi, modifiche e NOTICE ove applicabile. Conservare gli avvisi [Unicode](https://www.unicode.org/license.txt) e distinguere licenze alternative da condizioni cumulative. L’inventario fotografa la risoluzione di Cargo su più destinazioni. Prima della distribuzione ricostruire il contenuto del pacchetto effettivamente consegnato, compresi font, dizionari, codec, CEF, componenti scaricati e servizi esterni. Restano separati i diritti sui segni distintivi e le condizioni del servizio Hex.

Su macOS il progetto propone una distribuzione arm64. Il manifest desktop abilita Metal e funzioni di accessibilità, con una sezione specifica per aarch64. La compilazione incrociata di tre librerie per aarch64-apple-darwin è riuscita. Il collaudo dell’app richiede ancora collegamento finale, firma e apertura su macchina Apple Silicon, lettura con VoiceOver, tastiera italiana, dettatura e verifica della resa Retina. L’anteprima Office e il browser vanno misurati anche a processi secondari attivi.

#### Scrivania e pendenze

La [versione 1.0 di Hermes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0) offre un ambiente desktop e web per più macchine. Confrontare [hermes-agent](https://github.com/NousResearch/hermes-agent/tree/c69bcd99e2324974021530df293e6ff0d553e6c6) e [hermes-official-plugins](https://github.com/NousResearch/hermes-official-plugins/tree/a42a3b2208a9ea3ab20e9a48b9878ed18a51f9d2) con il riuso della sola vista delle attività. Provare la comunicazione fra agenti locali e remoti, le Agent Skills, gli incarichi ricorrenti, la libreria degli elaborati, la ripresa da telefono e la restituzione dei risultati a Drive. Per Computer Use circoscrivere la prova a documenti sintetici quando manchi una funzione ufficiale. Il controllo remoto del computer resta disattivato nella configurazione iniziale. Il plugin Gemini consultato indica Ultra o chiave API. Non attribuirgli la quota AI Pro né confonderlo con accesso a Meet, Docs e Drive, da verificare separatamente.

Trattare Hermes Peer, Bot Screen, Star Map, importazione ed esportazione degli specialisti, routines e connettori come capacità da verificare sulla distribuzione accessibile allo Studio. Provare il collegamento fra nodo e due postazioni anche con il desktop chiuso. L’esportazione di un agente deve conservare istruzioni, dipendenze e riferimenti senza incorporare credenziali. La mappa grafica deve potersi rigenerare dal Brain. Per il passaggio temporaneo del controllo fra agente e avvocato usare un ambiente dimostrativo isolato e verificare che durante l’intervento umano l’agente sospenda le proprie operazioni.

[Desktop Inbox](https://hermesagent.com/marketplace/desktop-inbox) è un [plugin di terzi](https://github.com/Nj07r/hermes-desktop-inbox/tree/6f15596861030a71215c1bb02306c960b11402a3), distinto dalla raccolta ufficiale. Il manifesto 1.0.0 prevede una coda alimentata anche da processi pianificati e notifiche. Le voci dipendono dalle sessioni Hermes. Riprendere il criterio di una domanda concreta per voce e il rinvio temporaneo. Collegare ogni voce a pratica, incarico, elaborato e revisione. Archiviare la conversazione non può chiudere una scadenza, approvare una bozza o autorizzare un invio. Se la coda si ricostruisce dallo stato esterno, si può sostituire la superficie senza migrare le pratiche. Adattare l’intero ambiente solo se riduce i passaggi tra strumenti anche su mobile e supera il collaudo di uscita.

#### Viste professionali adattive e collaborazione

[A2UI](https://a2ui.org/) è candidato per descrivere la vista, [AG-UI](https://github.com/ag-ui-protocol/ag-ui) per trasmettere gli eventi tra esecutore e interfaccia, [MCP Apps](https://apps.extensions.modelcontextprotocol.io/api/) per l’interazione associata a uno strumento. Provarli separatamente prima di combinarli. La vista deve restare utilizzabile con i controlli nativi se il componente aggiuntivo non è disponibile. Valutare cronologia processuale, tavola delle allegazioni, precedenti a confronto, contraddizioni probatorie, esame affiancato di fonti ed elaborati, revisione circoscritta, attività degli specialisti e pendenze.

Il rinvio selezionato deve riaprire identificativo, revisione e passo sull’originale. Una vista superata non applica operazioni alla revisione successiva. Le azioni della scrivania passano per M50. Il Frame autonomo resta differito.

[Yjs](https://docs.yjs.dev/) si valuta su copie sintetiche, con modifica simultanea in corpo e nota, interruzione e successiva sincronizzazione. Verificare su DOCX riaperto struttura OOXML, stili, revisioni, note, testo protetto e locator M51. La convergenza di due viste testuali non basta. Se la prova fallisce, limitarsi ad annotazioni separate e proposte sulla stessa base.

ArtCraft è sia patrimonio di primitive acquisibili sia possibile alternativa agli strumenti documentali Google. Non è necessario usare tutte le applicazioni o incorporare integralmente la UI egui. WordCraft per documenti e DOCX, PdfCraft per PDF, MailCraft per posta (da qualificare), GridCraft per tabelle e dati contabili/probatori, FigCraft per design e interfaccia, Craft-libs per primitive condivise. Eventuali altre applicazioni, DeckCraft incluso, solo se utili. REA e Craft Anything sono candidati come strumenti di sviluppo, ricostruzione e acquisizione, non necessariamente runtime del prodotto. Misurare codice recuperabile, test, licenze, dipendenze, residuo da scrivere. Non assumere maturità dalle stelle, non escludere genericamente per immaturità senza evidenze. Approfondire genealogia, fork, cloni indipendenti e commit unici.

ArtCraft L0: catalogo comandi headless come grammatica operativa comune, con intenti tipizzati, precondizioni, esiti, controlli e applicazione deterministica. Interfaccia e agenti usano la stessa primitiva. Le eventuali policy Cedar sono circoscritte alle necessità reali, non un sistema amministrativo di autorizzazioni. WordCraft/PdfCraft contribuiscono al Locator Engine. Crate candidati `craft-doc`, `craft-docx`, `craft-docpath`, `craft-pdf`, `craft-opc`, `craft-xml`, `craft-smime`, `craft-ber`, `craft-cms`, `craft-sqlite`, `craft-pst`, `craft-proof`, altri da qualificare individualmente. Non confondere craft-proof (correzione linguistica) con prove crittografiche. WordCraft: modelli documentali, DOCX, documenti binari, layout, rendering, engine, MCP. PdfCraft: comandi e primitive di rendering/estrazione, eventuali Hayro/XFDF/XFA. GridCraft/DuckDB per tabelle; test di resa visiva e impaginazione; Typst candidato. Non pretendere equivalenza fra applicazioni Craft e server collaborativi Workspace.

### NoteCraft

Repository verificato staticamente: https://github.com/AlienTechSoftware/notecraft . Progetto indipendente da Storytold/ArtCraft, presente fra le applicazioni comunitarie secondo la ricognizione. Ricostruzione clean-room dell'esperienza OneNote, Rust, cartelle e file ordinari, notebook/sezioni/pagine/sottopagine, `index.md` o `index.html`, risorse relative, metadati e identificativi, ricerca, diagrammi Mermaid, pagine composite, annotazioni, dettatura locale, import OneNote, CLI e MCP stdio, catalogo comune dei comandi. Nessun server NoteCraft necessario per la conservazione. Il README descrive anche funzioni incomplete o non qualificate; non assumere piena maturità o collaborazione concorrente sicura.

Manifesto letto: v0.0.34, licenza workspace MIT OR Apache-2.0, Rust 1.95; SHA blob Cargo.toml `ae8351061414c27d34bc86f0ceb5afedad110afc`, README `68f5e60d0b7142cdbfd6808af7228c4f799f1fee`, skill `SKILLS/nc-dom-ser/SKILL.md` `3cda3dfac0d85d416382ab9a698c82d9d434dfa5`. Sono identificativi di blob, non commit qualificati. Crate: notecraft-model, formats, store, engine, search, mcp, diagram, ocr, import, text, ink, math, voice-core/runtime. Separazione dal livello UI egui dichiarata. Specifica nc-dom-ser: parità strutturale, semantica e visuale Markdown/HTML, modello a blocchi, proprietà della pagina, risorse relative, test round-trip. Questi sono candidati per editor/navigatore Company Brain, blocchi e viste Frame, diagrammi, ricerca e manipolazione deterministica. NoteCraft non contiene la semantica giuridica di R33 né deve diventare secondo archivio canonico. Qualificare singoli crate, licenze transitive, dipendenze vendorizzate, sicurezza dei parser, concorrenza, round-trip e assenza di perdite. Non assumere che una cartella sincronizzata sia un backup indipendente.

### Posta e PEC

MailCraft e primitive S/MIME, BER, XML, CMS, PST, SQLite sono candidati. Pipeline `r33-pec-ingest`: IMAP watcher, acquisizione originale, verifica S/MIME, lettura daticert.xml, correlazione messaggio/ricevute di accettazione e consegna, deduplica per hash, proiezione degli elementi pertinenti nel Frame, outbox governata. Conservare tutti i messaggi PEC; IA può classificare e proporre, cancellazioni con conferma, nessun invio indebito. La validazione crittografica da sola non equivale a una pipeline PEC completa. Mail ordinaria visibile, posta e documenti accessibili anche in caso di indisponibilità di Google. MailCraft è un client: per indipendenza dalla posta Google servono backup e capacità di ripristinare il servizio, non il solo client.

### PCT, firma, fatturazione, attività

eSAW-Legal/PCT con due licenze resta essenziale; integrazione con fascicoli, atti, eventi, ricevute, buste, senza costruire inutilmente un redattore PCT completo. Firma digitale locale/remota, CAdES/PAdES, certificati e marche temporali da qualificare; sottoscrizione riservata al titolare. Fatturazione elettronica FatturaPA/SdI, compensi, proforma, pagamenti, riconciliazione. Calendar e Tasks, scadenze con controllo umano. Usare API ufficiali ove disponibili; automazione macOS (Shortcuts, App Intents, AXUIElement, AppleScript/JXA) quando necessario, senza aggirare protezioni. Non anticipare integrazioni non bloccanti il kickstart.

### Ricerca giuridica

Per una fonte pubblica provare prima il documento originale. [Context.dev](https://context.dev/) e [Firecrawl](https://www.firecrawl.dev/) sono alternative per acquisizione strutturata e raccolte di pagine. Playwright e [Chrome DevTools AXI](https://github.com/kunchenguid/axi) servono per passaggi interattivi, paginazione e contenuti dinamici. Non inoltrare fascicoli, credenziali o ricerche riservate ai servizi di prova. Per lo stesso insieme pubblico confrontare URL finale, data di acquisizione e di aggiornamento, impronta, titoli, tabelle, allegati, omissioni e riproduzione letterale. Ripetere dopo una modifica nota per misurare la freschezza. Scartare l’estrazione come fonte di citazione se manca il riscontro sull’originale.

Il [listino Context.dev](https://www.context.dev/pricing) indica 1.000 crediti mensili gratuiti e il [listino Firecrawl](https://www.firecrawl.dev/pricing) va confrontato per funzione e volume. Calcolare crediti, tentativi, pagine dinamiche e tempo di verifica per originale completo, includendo i fallimenti. L’offerta gratuita non equivale a prova di costo a regime. Nessuna sottoscrizione.

Simpliciter Business e MCP, Normattiva, EUR-Lex; candidati LawMCP (https://lawmcp.ai/), LexCraft-IT (https://github.com/LexCraft-IT/mcp-legal-it), Jurio (https://jurio.it/), Gestiolex Corpus (https://github.com/avvocati-e-mac/skill-legali/tree/main/Gestiolex%20Corpus), altri progetti normattiva-mcp, it-eli-mcp, Ansvar Gateway. Verificare copertura, licenze, condizioni, precisione e provenienza. Il Source Validator riscontra indipendentemente le fonti; ricerca deliberata di precedenti contrari, nessuna citazione inventata. AnonyMCP è candidato alla pseudonimizzazione, non banca dati.

### Comunicazioni e mobilità

WhatsApp come ingresso clienti (gateway da qualificare), centralino Zadarma con agente Elena, numero verde, trasferimenti ai due avvocati, riepiloghi e appuntamenti ove consentiti. Integrazioni Apple: Continuity Camera, scansione iPhone tramite VNDocumentCamera, OCR locale, QuickLook Preview Extensions, Handoff, Universal Clipboard, App Intents, Shortcuts, WidgetKit/Live Activities per scadenze con riservatezza. Voce/dettatura e trascrizione locale. Nessun tablet necessario; Android non prioritario nel regime Apple.

### M49. Acquisizioni ArtCraft

La valutazione di ArtCraft comprende integralmente il lavoro di ricognizione, estrazione e qualificazione del Cantiere. La comparazione fra soluzioni richiede che ciascuna sia valutata tenendo conto delle primitive già disponibili.

Non considerare ArtCraft una semplice raccolta di applicazioni grafiche o di accessori delle postazioni professionali.

#### Confronto con i convertitori e i lettori alternativi

MarkItDown, Docling, Docling.rs e OpenDataLoader PDF restano termini di confronto per ingestione, tabelle, ordine di lettura e recupero dei riferimenti. Una conversione utile per la ricerca non è di per sé idonea alla citazione letterale o alla revisione di un atto. Verificare a parità di originale note, intestazioni, pagine, paragrafi, caratteri speciali, commenti e revisioni. Separare WordCraft MCP, PdfCraft, il launcher e le librerie condivise. La scelta di un lettore non vincola il formato del futuro Frame.

### M50. Grammatica operativa canonica

La metodologia [axi](https://github.com/kunchenguid/axi/tree/24e24dc5d14ed74bdb1b4caa92bb2c78655c202f) e l’esempio [gh-axi](https://github.com/kunchenguid/gh-axi/tree/b7714230af6be0ebd09b992ff903fdb2a96360d2) disciplinano il contenuto della risposta anche quando il trasporto è MCP. Per WordCraft, PdfCraft, Drive, ricerca e ricevute PEC, offrire una richiesta non interattiva con campi selezionabili, conteggio totale e restituito, rinvio al seguito e operazioni successive. In caso di riferimento scaduto restituire un errore strutturato con l’azione di aggiornamento. Il dettaglio risolve la fonte nella pratica pertinente e controlla versione, posizione e impronta. TOON è un’opzione per righe uniformi. Confrontare sempre JSON a parità di campi, includendo il costo delle aperture successive. Per un controllo integrale rendere disponibile il lotto completo.

La [prova GitHub pubblicata](https://github.com/kunchenguid/axi/blob/24e24dc5d14ed74bdb1b4caa92bb2c78655c202f/bench-github/published-results/STUDY.md) prevede 17 compiti, cinque condizioni e cinque ripetizioni, con Sonnet 4.6 anche come giudice. Replicare separatamente la prova browser. Congelare dati, modello e strumenti, aggiungere riscontri deterministici indipendenti e misurare errori, token, costo e latenza. Le misure locali in byte non convalidano i risultati dichiarati.

Dal [collaudo parziale di IronClaw](https://github.com/avvpignata-git/R32-Cantiere/blob/a466ba16bfbfbdbd85ed465f848c40c9c3b84542/discovery/evidence/2026-12-13/ironclaw/REPORT.md) si ricava la distinzione tra catalogo L0, strumenti disponibili per il singolo incarico e verifica della singola lettura. Il catalogo resta unico. L’adattatore distingue un insieme esplicito, l’assenza di strumenti e il richiamo di un profilo. L’assenza di strumenti non deve attivare implicitamente un profilo più ampio. In lettura vanno risolti pratica, fonte, revisione, impronta e posizione. Il controllo si integra nel canale esistente. Restano esclusi il demone completo e un sistema autonomo di gestione delle autorizzazioni, che non occorrono per questa funzione.

Preservare l'indirizzo relativo all'acquisizione del Catalogo Comandi ArtCraft quale possibile grammatica operativa canonica del livello deterministico.

Valutare la sua utilizzabilità headless attraverso:

- interfaccia professionale;
- CLI;
- MCP;
- agenti;
- strumenti di automazione.

Le operazioni devono essere rappresentabili mediante intenti e comandi tipizzati, con effetti deterministici e verificabili.

### M51. Locator Engine

Preservare la ricognizione relativa a WordCraft, PdfCraft e alle primitive di localizzazione strutturale.

Approfondire i locator canonici fondati su:

- identificativo del documento;
- archive_sha256 o impronta equivalente;
- percorso strutturale;
- estratto verbatim;
- hash del contenuto;
- invalidazione selettiva.

Distinguere rigorosamente citazione letterale, parafrasi e inferenza.

Il Case Assistant e gli esecutori devono poter recuperare puntualmente il testo pertinente dall'originale senza dover caricare necessariamente l'intero documento.

### M52. Librerie Craft

Preservare l'esame delle librerie e delle componenti relative a:

- S/MIME;
- BER;
- XML;
- OPC;
- SQLite;
- integrità documentale;
- prove informatiche;
- WordCraft MCP;
- PdfCraft;
- ulteriori crate individuate.

Verificare le licenze effettive, le dipendenze, la compilazione e la possibilità di estrarre le singole funzioni.

### M53. PEC e dominio professionale italiano

Per la prova integrata usare una PEC sintetica durante una revisione circoscritta. Ripetere dopo la chiusura dell’interfaccia, con duplicato e interruzione del nodo. Conservare il messaggio, distinguere l’affermazione contraria dal fatto documentato e riaprire la fonte esatta. La conseguenza attesa è una pendenza con il confronto e l’indicazione delle parti interessate. Nessuna modifica dell’originale, spedizione, variazione definitiva di scadenza o assegnazione a una pratica incerta. La simulazione non qualifica il canale PEC reale.

Preservare le acquisizioni relative alla pipeline PEC:

- acquisizione IMAP;
- verifica S/MIME;
- daticert.xml;
- correlazione delle ricevute;
- accettazione e consegna;
- RdAC;
- deduplicazione;
- hash;
- conservazione degli originali;
- proiezione delle informazioni nella pratica;
- predisposizione degli invii soggetti al necessario intervento dell'avvocato.

Mantenere inoltre nel perimetro di valutazione:

- PCT;
- eSAW;
- firma digitale;
- scadenze processuali;
- fatturazione elettronica;
- automazioni professionali;
- integrazioni macOS e iPhone già individuate.

Non ricostruire da zero componenti già disponibili in strumenti professionali o nelle librerie acquisite.

## 11. Acquisizione e ricomposizione tecnologica

Il Cantiere parte da una lavorazione completa e riproducibile. Ogni nuova ricerca individua il problema da risolvere, la componente che potrebbe sostituire o integrare, il caso di prova e il lavoro residuo. Si privilegiano acquisizione, integrazione e confronto sullo stesso elaborato. L’ampiezza del repertorio non impone ulteriori censimenti prima di avviare il prototipo.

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

Esame diretto dei manifesti Cargo già effettuato:

| Repository | Riscontro statico | SHA blob manifesto |
|---|---|---|
| Durare | 0.6.0, MIT OR Apache-2.0, MSRV 1.88, backend SQLite selezionabile senza PostgreSQL, conductor/admin/otel opt-in, lockfile upstream non committato | 9878b666ec4bacbb468dc5c8a8e276ac943449fb |
| Rig | MIT, workspace modulare, rig-core/rig-harness/plugin da esaminare | 080806da0c6bc2dbc2efc3e7da515398ee4a62d3 |
| RMCP | 3.13.0, Apache-2.0, MSRV 1.88 | 95147d20be66ce4c0c5b12953083cd8a31990996 |
| LLGuidance | parser Rust separabile da python_ext, MSRV 1.87, licenza crate da verificare | 881c29deafe91fe15c954b4ee47993f8db3b59ef |
| Craft-libs | workspace MIT OR Apache-2.0, MSRV 1.95 | 779d1b7acefb30390aa8a56a90a12fbaaa09b04c |
| WordCraft | workspace 0.21.0, MIT OR Apache-2.0, MSRV 1.95, Craft-libs pin `21804e1e7e523b7d17d6ad6b80d401eee3e14320` | 05a1883514e1ab691ee00d62416d2fbe755c2b0d |
| gepars | gepa 0.1.0, MIT, reqwest, upstream dichiarato nicholasjpaterno/gepa | 3ca1d11b8a796865e21a3c09b9213ea3bf258e1a |

Questi riscontri non equivalgono a compilazioni o licenze transitive verificate. Acquisizioni Rust mirate: Durare SQLite e alternative per lacune di durata, Rig/rig-harness se serve un runtime alternativo, RMCP, primitive ArtCraft/NoteCraft. LLGuidance è utile soprattutto per decoder locali compatibili, non imporlo sui provider chiusi. Agent Graph è un riferimento Node dichiarativo, non sostituisce un motore durevole Rust. OpenViking ha profili di licenza da verificare (AGPL nel nucleo secondo precedente ricognizione); nessuna incorporazione di copyleft senza specifica valutazione, non formulare automaticamente giudizi legali di incompatibilità.

Metodo di acquisizione: URL esatto, commit SHA (non blob), licenza SPDX e testi, dipendenze e licenze transitive, genealogia, manutenzione, esame di build.rs e proc macro prima di esecuzione, sandbox senza segreti, feature minime, lockfile dedicato se necessario, cargo check/test selettivi, test differenziali e prova d'integrazione in una sezione R33. Distinguere ACQUIRE, ADAPT/EXTRACT, DEVELOP, REJECT con motivazione. Misurare lavoro evitato e lavoro residuo, non popolarità. Non spacciarsi per riproducibili se si usa fallback unlocked. Non trasformare lo scouting in una raccolta indefinita di link.

Prototipi comuni H01–H15: identità, delega runtime ufficiale, abbonamento, API, locale, scambio risultati, revisione indipendente, arresto coordinatore, quota, cambio runtime, obbligatori, fonti, consumi distinti, testi approvati, qualità finale. Fixture sintetica identica; fake executor e fault injection prima delle prove autenticate; cancellazione, effetti esterni idempotenti, nessun zombie, ripresa selettiva, niente downgrade. P0 Antigravity SDK, Strands AI Functions, Orkestra, PyModel, Maestro, Gembassy, L-MAD/L-MARS, LegalQuants e ArtCraft. P1 Hybrid Orchestrator, Claude Mem/OpenViking/ICM/MCPMate/CodMate/OpenHarness/AGY/Hermes/GEPA/Meta-Harness; P2 Basis/Octos/AgentsOS. REA/Craft Anything: isolare Coordination Kernel, Runtime Adapters, Brain Compiler, Context Navigator, Professional Verification; analisi licenze e dipendenze per file/commit, compilazioni isolate e test differenziali; nessuna acquisizione automatica presunta. Frame differito, SwiftUI da dimensionare dopo MCP Apps, Workspace MCP ufficiali dove sufficienti, PEC/PCT/firma/ArtCraft indispensabili. Non modificare main né impegnare spesa. 
Fonti ulteriori da conservare: https://arxiv.org/abs/2612.15688 (AgentsOS, dato 10000 agenti/643 MB dichiarato, non inferenza); https://github.com/curtisalexander/mlx-pi ; https://github.com/microsoft/markitdown ; https://github.com/docling-project/docling ; https://github.com/docling-project/docling.rs ; https://github.com/opendataloader-project/opendataloader-pdf ; https://developers.google.com/workspace/guides/configure-mcp-servers ; https://codelabs.developers.google.com/google-workspace-mcp-antigravity ; https://notebook.google.com/notebook/0e5d34e8-6086-4812-a889-50223e03058b (contenuto privato non consultato direttamente).


P0 comprende anche Company Brain, G0, Decision Tool e PCR-LAB. P1 e P2 sono priorità relative di acquisizione, non rinunce. I risultati sperimentali e i blocchi operativi sono in Current State.

#### Piattaforme agentiche come donatori

Per OpenDAN esaminare separatamente il percorso src/frame/opendan, la gestione dei messaggi, l’identità, i servizi di inferenza e la gestione dei lavori. Per GigaOS verificare se il bus tipizzato abbia un’implementazione utilizzabile oltre alla specifica. Per AgentsOS e ChittiOS distinguere specifica, sorgenti, compilazione, avvio di immagine riproducibile, esecuzione in macchina virtuale e prova fisica. Solo una dimostrazione ripetibile permette di attribuire a un componente una funzione effettiva. Studiare risveglio, ciclo di vita, messaggistica e gestione delle risorse al di sopra di Linux prima di ipotizzare la sostituzione del sistema operativo.

Per ZeroClaw e IronClaw isolare rispettivamente i servizi di esecuzione e i meccanismi di estensione o isolamento pertinenti. Valutare i costi introdotti da daemon, dipendenze, archivio interno e sandbox. Nessun sistema di gestione amministrativa dello Studio viene acquisito per il solo fatto che sia incluso nella piattaforma.

### M19. Laboratorio sperimentale

Utilizzare, ove opportuno, l'hardware già disponibile, comprese eventuali macchine di laboratorio.

Le prove bare-metal o in macchina virtuale devono essere condotte in ambiente isolato, senza modifiche non autorizzate ai dischi o ai sistemi produttivi.

Non confondere l'esistenza di un repository, la disponibilità di un'immagine o la predisposizione di un protocollo sperimentale con l'avvenuta compilazione e il superamento dei test.

### M55. Alternative di composizione del sistema

I tre pareri indipendenti sulla configurazione complessiva convergono sui punti seguenti.

- Google Drive quale fonte canonica;
- Agent Skills;
- ICM Architect;
- acquisizione selettiva delle convenzioni Infinite Brain OS;
- riduzione delle duplicazioni fra runtime e harness;
- ricerca deterministica;
- portabilità del patrimonio metodologico;
- necessità di qualificare gli abbonamenti.

Permangono divergenze significative.

Il primo parere propone un'architettura modulare composta prevalentemente da NixOS, Restate, Rig, Paperclip, Hindsight e Freehand.

Il secondo propone una configurazione radicalmente minimale, basata su Linux, harness esistenti, ICM, Agent Skills, convenzioni Infinite Brain OS e primitive deterministiche, rinviando l'introduzione di ulteriori runtime e motori di memoria.

Il terzo propone NixOS, GBrain, ICM, Agent Skills, esecutori ufficiali e Paperclip in una fase successiva, mantenendo Restate, Hindsight e Freehand quali alternative.

Tali differenze costituiscono materiale utile per elaborare configurazioni realmente alternative.

#### Confronto delle soluzioni e dello sviluppo residuo

| Parere | Funzioni affidate a componenti esistenti | Lavoro proprio stimato nel parere | Limite del confronto |
|---|---|---|---|
| 1 · Modulare | Paperclip per incarichi, Restate per durata, Rig e FreeHand per esecuzione, Hindsight per richiamo, ICM e Agent Skills per metodo | 3.500–5.000 righe, due o tre settimane di una persona. Connettori Drive, Gmail, Calendar e PEC, risoluzione della pratica, raccordi MCP e primitive forensi | Comprende funzioni documentali che gli altri perimetri rinviano. Il costo di gestione dei servizi va aggiunto |
| 2 · Minimo | Esecutori ufficiali, Drive, cartelle ICM, convenzioni Infinite Brain OS, skill, Linux essenziale e automazioni Workspace | 5–15 giornate, circa 1.000–2.500 righe di connettori e controlli. Altre 4.000–7.000 righe nell’ipotesi di estendere il nucleo legale italiano | Il grosso del lavoro metodologico sulle competenze resta fuori dal conteggio del codice |
| 3 · Indice ricostruibile | NixOS, proiezione GBrain, esecutori ufficiali, Paperclip differito | 150–400 righe per replica e indice, 150–400 per risoluzione della pratica, 100–300 per controllo delle schede, 300–800 per eventi successivi, 200–500 per configurazione | Il rapporto indica 800–2.000 righe più configurazione. La somma delle quattro voci di codice è 700–1.900. Va chiarita la differenza prima di usare la stima |

Il primo parere preferisce Hindsight ed esclude GBrain nella sua combinazione. Il secondo mantiene in riserva livelli ulteriori di memoria. Il terzo preferisce GBrain per un indice sostituibile. Queste alternative riguardano il recupero del patrimonio. Nessuna risolve da sola la continuità del testo approvato. Le stime non possono essere sommate né convertite in un’offerta di sviluppo. Le valutazioni relative a singole domande indipendenti non si applicano automaticamente alla preparazione di un atto.

### M56. Continuità del lavoro su uno stesso elaborato

Per un incarico che si sviluppa attraverso centinaia di interventi, i tre pareri specialistici sulla continuità del lavoro concordano sui requisiti seguenti.

- necessità della manutenzione attiva del contesto;
- stato esterno alle sessioni;
- preservazione deterministica delle parti approvate;
- superamento della dipendenza dalle compattazioni generiche;
- possibilità di cambiare esecutore;
- aggiornamenti selettivi;
- epoche cognitive o microsessioni;
- utilizzazione combinata di strumenti deterministici e cognitivi.

Permangono divergenze sulla frequenza di intervento del Context Manager, sull'obbligatorietà di una sua invocazione a ogni iterazione e sulle tecnologie necessarie per implementarlo.

Il confronto sulla funzione unitaria del Context Manager riguarda i pareri consultivi. Nel progetto la ricezione universale si attua secondo M39, la manutenzione secondo M40 e la ricomposizione selettiva secondo M44.

#### Che cosa cambia dopo le tre repliche

Il primo consulente ritira l’eliminazione della manutenzione cognitiva permanente. Propone un oggetto durevole per atto, una sezione corrente stabile e aggiornamenti selettivi. Conferma la preferenza per Hindsight e per i componenti modulari. R33 distingue il richiamo di un’informazione dalla sua efficacia probatoria e tiene aperta la soluzione più semplice.

Il secondo separa conservazione documentale, cura del pacchetto di lavoro ed esecuzione in sessioni brevi. Suggerisce una ricomposizione al mutare del sottocompito, a richiesta o a una soglia di occupazione della finestra. L’ipotesi del 40–50% è parametro di confronto, senza automatismi. Il deposito delle parti approvate può avvenire sul documento nativo se la protezione è verificabile.

Il terzo ritira l’ipotesi del semplice selettore all’ingresso, la stima fondata su incarichi isolati e il test limitato alla prima risposta. Distingue il catalogo delle fonti dalla manutenzione del lavoro e considera Hindsight anche per il passaggio da un atto all’altro. Propone un confronto fra elaborazioni complete e ripartenze controllate prima dell’esaurimento della finestra. Usare pratiche sintetiche negli ambienti di sviluppo.

La soluzione preferita separa la disponibilità continuativa dei tre assistenti dalla frequenza delle operazioni costose. Il Case Assistant presidia la memoria della pratica e lo Skill Assistant l’equipaggiamento professionale. Il Compliance Sentinel richiama i vincoli. Tutti e tre ricevono la richiesta originale. Non si presume trasferibile ai tre assistenti il vantaggio economico simulato per un solo curatore.

### M58. Attendibilità delle risultanze

Distinguere in tutti i rapporti:

- funzionalità dichiarate;
- documentazione consultata;
- codice effettivamente presente;
- codice compilato;
- componenti realmente acquisibili;
- risultati sperimentali;
- ipotesi architetturali;
- condizioni contrattuali da verificare.

Le consultazioni costituiscono materiale di orientamento e confronto, non certificazione delle prestazioni o delle licenze dichiarate.

#### Repertorio delle revisioni indicate nei pareri

Riferimenti di ricerca dichiarati dai consulenti. Le sigle abbreviate non certificano la provenienza del codice locale, la compilazione o il diritto di incorporarlo. Per qualificare il riuso servono commit integrale, file effettivo, licenza pertinente, dipendenze, prova riproducibile e costo di manutenzione. Conservare anche le diverse revisioni già esaminate per altri scopi.

| Funzione | Riferimenti segnalati | Verifica dirimente |
|---|---|---|
| Metodo | RinDig/icm-architect 5f204fb, starmynd-org/infinite-brain-os c8f61e5, agentskills/agentskills 83021e2 | Separare convenzioni, contenuti, esempi e validatori. Verificare che il portatore di una skill possa operare senza il generatore |
| Memoria | garrytan/gbrain 31059ba3, vectorize-io/hindsight fe2a6dd | Nei pareri compare anche hindsightai/hindsight. Accertare identità e provenienza prima di attribuire licenze o risultati |
| Coordinamento | paperclipai/paperclip 96865cc2, microsoft/FreeHand 67a9683, Restate 28e6f2b958b2, Rig d6f4ed30f6db | Separare scheduler, ciclo dell’agente, durata, adattatori e costi di esercizio |
| Runtime | ZeroClaw 3dfe4a2932fc, IronClaw b0b999d96781, buckyos/buckyos b3ec849, GigaAssistant/gigaos 347029f | Accertare quali parti siano codice autonomamente estraibile. Verificare il perimetro AGPL segnalato per BuckyOS e le incertezze su implementazione e licenza di GigaOS |
| Nodo e documenti | getumbrel/umbrel c7f382f, WordCraft 7374341, PdfCraft 80acbd0 | Verificare separatamente utilizzo professionale della piattaforma e riuso delle singole librerie |

I collegamenti per materia sono piste delle ricognizioni, con lo stesso grado di cautela delle revisioni sopra indicate.

**Esecuzione** · [anomalyco/opencode](https://github.com/anomalyco/opencode), [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI), [earendil-works/pi](https://github.com/earendil-works/pi), [google/adk-python](https://github.com/google/adk-python), [HKUDS/OpenHarness](https://github.com/HKUDS/OpenHarness), [microsoft/agent-framework](https://github.com/microsoft/agent-framework), [microsoft/FreeHand](https://github.com/microsoft/FreeHand), [nousresearch/hermes-agent](https://github.com/nousresearch/hermes-agent), [octos-org/octos](https://github.com/octos-org/octos), [oops-rs/basis](https://github.com/oops-rs/basis), [openai/openai-agents-python](https://github.com/openai/openai-agents-python), [paperclipai/paperclip](https://github.com/paperclipai/paperclip), [restatedev/restate](https://github.com/restatedev/restate), [strands-agents/sdk-python](https://github.com/strands-agents/sdk-python).

**Integrazioni** · [affaan-m/ecc](https://github.com/affaan-m/ecc), [ATtacK030130/antigrative-dashboard](https://github.com/ATtacK030130/antigrative-dashboard), [Autonomous-Agentic-Workflows/antigravity-sdk-python-agent-workflow](https://github.com/Autonomous-Agentic-Workflows/antigravity-sdk-python-agent-workflow), [baryonlabs/pi-agent-harness](https://github.com/baryonlabs/pi-agent-harness), [d-s-Choi/oh-my-ag](https://github.com/d-s-Choi/oh-my-ag), [first-fluke/oh-my-ag](https://github.com/first-fluke/oh-my-ag), [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli), [jiridanek/agy-acp](https://github.com/jiridanek/agy-acp), [Joonghyun-Lee-Frieren/oh-my-antigravity](https://github.com/Joonghyun-Lee-Frieren/oh-my-antigravity), [openclaw/acpx](https://github.com/openclaw/acpx), [pingdotgg/t3code](https://github.com/pingdotgg/t3code), [r3dlex/oh-my-antigravity](https://github.com/r3dlex/oh-my-antigravity), [shubzkothekar/antigravity-acp](https://github.com/shubzkothekar/antigravity-acp), [sibbl/google-antigravity-acp](https://github.com/sibbl/google-antigravity-acp), [tern/agy-orchestrator](https://github.com/tern/agy-orchestrator), [TurnaboutHero/oh-my-antigravity](https://github.com/TurnaboutHero/oh-my-antigravity).

**Nodo** · [canonical/snapd](https://github.com/canonical/snapd), [containers/bootc](https://github.com/containers/bootc), [flatcar/Flatcar](https://github.com/flatcar/Flatcar), [getumbrel/umbrel](https://github.com/getumbrel/umbrel), [IceWhaleTech/CasaOS](https://github.com/IceWhaleTech/CasaOS), [IceWhaleTech/ZimaOS](https://github.com/IceWhaleTech/ZimaOS), [kairos-io/kairos](https://github.com/kairos-io/kairos), [NixOS/nixpkgs](https://github.com/NixOS/nixpkgs), [openmediavault/openmediavault](https://github.com/openmediavault/openmediavault), [openSUSE/microos](https://github.com/openSUSE/microos), [siderolabs/talos](https://github.com/siderolabs/talos), [truenas/middleware](https://github.com/truenas/middleware), [ublue-os/ucore](https://github.com/ublue-os/ucore).

**Patrimonio** · [garrytan/gbrain](https://github.com/garrytan/gbrain), [jggomez/expert-ai-developer-skills](https://github.com/jggomez/expert-ai-developer-skills), [npintaux/maestro](https://github.com/npintaux/maestro), [starmynd-org/infinite-brain-os](https://github.com/starmynd-org/infinite-brain-os), [storytold/craft-launcher](https://github.com/storytold/craft-launcher), [vectorize-io/hindsight](https://github.com/vectorize-io/hindsight).

**Piattaforme** · [buckyos/buckyos](https://github.com/buckyos/buckyos), [chittios/chitti](https://github.com/chittios/chitti), [fingersnail/AgentOS](https://github.com/fingersnail/AgentOS), [GigaAssistant/gigaos](https://github.com/GigaAssistant/gigaos), [nearai/ironclaw](https://github.com/nearai/ironclaw), [zeroclaw-labs/zeroclaw](https://github.com/zeroclaw-labs/zeroclaw).

### M59. Matrice funzionale unitaria

Le revisioni collegate identificano i materiali esaminati. I file di licenza alla radice riportano MIT per Hermes, plugin ufficiali, Desktop Inbox, First Mate, Treehouse, No Mistakes, Tasks AXI, Lavish AXI, AXI, gh-axi, Infinite Brain OS e Harness e Deep Agents. Per Honcho risulta AGPL, per Cognee e Harness² Apache 2.0. Questi riscontri non qualificano le dipendenze, le credenziali dei servizi o la distribuibilità di ogni singola estrazione. L’acquisizione proposta riguarda anzitutto i metodi e i contratti. Per il codice resta necessaria la verifica sul file e sulla versione effettivamente incorporati.

Per ogni novità si confrontano la soluzione vigente, la soluzione priva del componente esaminato e quella che lo sostituisce. Si precisa quale operazione diventa possibile, quale limite effettivo viene rimosso, quale componente o passaggio manuale diventa superfluo e quali dipendenze restano. Se la proposta apre una possibilità prima assente, la prova riproduce il nuovo incarico e misura anche il lavoro richiesto ai due avvocati. Se non cambia alcun esito utile e aumenta la manutenzione, si conserva la configurazione più semplice.

La conclusione si applica al disegno complessivo, ai contratti, alle integrazioni, all’organico, ai collaudi e alle stime economiche. Una soluzione esclusa conserva la ragione tecnica o professionale dell’esclusione e la condizione che potrebbe riaprire l’esame. Una soluzione priva di prove sufficienti resta da qualificare. Sono eliminati dal testo corrente i presupposti incompatibili con la scelta vigente.

Ricondurre tutti i candidati, precedenti e sopravvenuti, a una matrice funzionale unitaria.

Per ciascuna tecnologia indicare:

- funzione effettiva;
- livello architetturale;
- componenti acquisibili;
- repository e commit qualificato;
- licenza;
- dipendenze;
- maturità;
- interoperabilità;
- sovrapposizioni;
- alternative;
- costo di integrazione;
- costo operativo;
- prove effettuate;
- criticità residue.

Non assegnare priorità a una tecnologia per la sola novità.

## 12. Legal Performance Lab e qualificazione

#### R33 operativo e R33 Lab

R33 operativo utilizza esclusivamente configurazioni qualificate. Il Cantiere realizza gli esperimenti, R33 Lab confronta le varianti e PCR-LAB custodisce i casi di controllo indipendenti. Il laboratorio usa dati sintetici o pubblici, senza sincronizzazione automatica verso le regole dello Studio. Ogni prova distingue la correzione circoscritta a un incarico dalla modifica di una competenza riutilizzabile.

Il ciclo Wager e Verdict riguarda soltanto le modifiche tecniche e metodologiche. La Skill Factory formula prima della prova il problema, l’ipotesi causale, la modifica minima, il risultato atteso, i criteri di successo e le regressioni da escludere. Per esempio, se la protezione delle conclusioni viene dimenticata dopo il cambio di esecutore, provare il recupero mirato della prescrizione. Includere il caso opposto in cui l’avvocato estende espressamente la correzione alle conclusioni. Bloccare entrambe le operazioni è un fallimento.

Per la competenza confrontare [SkillOpt](https://github.com/microsoft/SkillOpt) e il [metodo proposto](https://arxiv.org/abs/2605.23904) con una correzione manuale circoscritta. Adattare [SkillsBench](https://www.skillsbench.ai/) e il relativo [studio](https://arxiv.org/abs/2602.12670) al confronto fra nessuna skill, skill vigente e candidata. A parità di incarico distinguere l’effetto dell’istruzione (GEPA), della competenza e dell’harness. Non occorre mantenere tre sistemi di ottimizzazione.

PCR-LAB riserva casi non utilizzati per la modifica, ripete su un secondo ambiente e distingue guadagno locale, trasferibilità e regressioni. Il Verdict indica se mantenere la versione operativa, rinviare la candidata a correzione o proporla per l’approvazione. Una regressione critica prevale sul guadagno medio. Il Dot non approva il proprio lavoro. Nessuna modifica automatica del patrimonio professionale.

[Harness²](https://arxiv.org/abs/2610.14224) e il [codice di Google Research](https://github.com/google-research/harness2/tree/6868817518876de8fd170c6a8354daca273b6191) suggeriscono due cicli. Sul singolo compito proporre una modifica, provarla a condizioni costanti e combinare solo gli interventi di cui si distingue l’effetto. Fra compiti diversi conservare ciò che migliora il metodo sperimentale. Variare separatamente skill, strumenti deterministici, subagenti, hook, procedura e controllo dell’esecuzione. Confrontare GEPA per l’ottimizzazione di istruzioni, Meta-Harness per la configurazione complessiva e RRSI per la reiterazione delle proposte sul medesimo insieme di errori. A pari budget misurare anche regressioni fuori campione. Il giudizio del proponente non basta.

La [Self-Improvement Memory](https://lucasxinyu.github.io/sim/) riguarda l’esperienza tecnica trasferibile a un altro modello. Per un esperimento significativo registrare problema, ipotesi e ragione della modifica, risultato atteso, osservazione, modello o assenza di modello, configurazione, versione del codice, condizioni e prova riproducibile. Nessuna raccolta generalizzata delle decisioni degli avvocati.

[deepagents](https://github.com/langchain-ai/deepagents/tree/b07213c12789e57092e9cfe02e9dc3155664d5eb) è candidato come harness alternativo. In libs/deepagents/deepagents/graph.py confrontare la composizione di strumenti, middleware, skill e sottogruppi con la delega nativa. Se basta un singolo adattatore, evitare l’intero grafo aggiuntivo. [LangSmith Managed Agents](https://www.langchain.com/langsmith/managed-agents) costituisce il confronto gestito. Da [LangSmith Engine](https://www.langchain.com/langsmith/engine) acquisire il metodo di individuazione degli errori dalle esecuzioni e la generazione di casi avversi. Una lacuna nella conoscenza del singolo caso richiede recupero della fonte. Un errore ricorrente su casi diversi può motivare una proposta alla Skill Factory. Nessuna adozione commerciale o trasmissione di tracce professionali.

Laboratorio permanente di valutazione e miglioramento, non ulteriore applicazione quotidiana per gli avvocati. Cinque responsabilità logiche: Benchmark Registry, Evaluation Engine, Model Qualification, Skill Evolution, Harness Evolution. Il laboratorio può essere Python, riutilizzando runner esistenti; non riscrivere tutto in Rust. Il prodotto mantiene le proprie primitive Rust quando utili. Il laboratorio non è prerequisito bloccante del kickstart Google. Misurare la configurazione completa modello + harness + skill + strumenti + contesto + impostazioni, non il modello isolato. Distinguere risultati pubblicati da terzi, prove direttamente riprodotte, stime e valori non osservabili.

Benchmark Registry: conservare modello/versione, provider, benchmark/versione, harness, skill, strumenti, giurisdizione, tipo di incarico, campione, metodo e modello giudice, data, metriche originarie, costo, quota, latenza, fonte e limiti. Non aggregare indiscriminatamente classifiche eterogenee. Capability Router: prima escludere configurazioni inadeguate per qualità, riservatezza e affidabilità; fra le rimanenti privilegiare quella migliore per il compito e ottimizzare risorse senza degradare standard. Possibili esecutori: Gemini Notebook, Gemini Agent, Minis, GPT, Claude, harness esterni, modelli locali qualificati e primitive deterministiche. Non presumere API o quote disponibili. Qualificare ogni ruolo permanente e Case Director mediante prove funzionali distinte dalla mera materia giuridica: pianificazione, estrazione, analisi probatoria, ricerca, strategia, redazione, revisione, confutazione, fonte, stile, impaginazione, consegna e continuità.

- Harvey LAB https://github.com/harveyai/harvey-labs : oltre 1.200 attività, 24 aree, oltre 75.000 criteri dichiarati; runner, grader, rubriche, libreria Python lab-core (release 1.4.0 riportata). Acquisire separatamente codice e dataset, verificare licenze e condizioni dei materiali.
- Artificial Analysis LAB-AA v1.1 https://artificialanalysis.ai/evaluations/harvey-lab-aa : 120 incarichi riservati, 24 aree, controllo delle allucinazioni materiali; Stirrup https://github.com/ArtificialAnalysis/Stirrup come harness sperimentale Python con tool, skill, subagenti, sandbox.
- Vals https://www.vals.ai/benchmarks/hlab-v1 : metodologia distinta; Mercor https://www.mercor.com/apex/partner-benchmarks/harvey-lab-leaderboard/ : 1.749 incarichi dichiarati, tre esecuzioni. Non confrontare percentuali senza identità di protocollo.
- LegalBench: 162 attività, sei dimensioni (issue spotting, rule recall, application, conclusion, interpretation, rhetorical understanding), 40 autori dichiarati. Vals Legal Research Bench: 413 quesiti, 5 pubblici, 200 in licenza, 208 riservati; non acquistare il dataset in questa fase.
- JuriFindIT https://aclanthology.org/2026.findings-eacl.221/ : 895 quesiti esperti, 169.301 generati, oltre 23.000 articoli collegati, diritto civile, penale, AML e privacy. Distinguere quesiti esperti e generati. JustifIT-QA https://aclanthology.org/2026.emnlp-main.593/ : risposte giuridiche italiane e passaggi normativi di supporto, critica e revisione.
- Caucus https://github.com/gral-digital/caucus ; OpenLegalBenchmark https://github.com/LegalAIgroup/OpenLegalBenchmark ; EU Legal Data Curation https://github.com/MercorEUplatform/EU-Legal-Data-Curation ; Awesome Legal Benchmarks https://github.com/narcolepticchicken/awesome-legal-benchmarks ; italian-legal-llm-panel nel repertorio https://github.com/avvocati-e-mac/skill-legali . Candidati da qualificare, non acquisizioni completate.
- EuLLM legal-it-8b https://huggingface.co/EuLLM/legal-it-8b : candidato locale alimentato da fonti normative verificate, non ricercatore autonomo; scheda segnala allucinazioni senza contesto e copertura giurisprudenziale non generale. Mac Studio condizionato al finanziamento.

Tutti i numeri precedenti derivano dalla ricognizione documentale della conversazione, non da riproduzione indipendente. Verificare versioni, fonti originarie, licenze, commit e classifiche live prima dell'uso. Non sostenere costi di benchmark senza autorizzazione. Usare campioni sintetici e fonti pubbliche nel CANTIERE.

Meta-Harness https://github.com/stanford-iris-lab/meta-harness ; paper https://arxiv.org/abs/2603.28052 (Lee, Nair, Zhang, Lee, Khattab, Finn; 30 marzo 2026). Ottimizzatore a modello fisso accede a codice, configurazioni, risultati e tracce osservabili delle sperimentazioni per proporre modifiche eseguibili. Miglioramenti dichiarati: classificazione +7,7 punti con un quarto dei token contestuali rispetto a riferimento; retrieval matematico +4,7 punti medi su cinque modelli non utilizzati per ottimizzazione; miglioramenti TerminalBench-2. Non generalizzare i valori. File ONBOARDING.md letto direttamente, blob 383b0d109bac333146d94c52e1aed8bbe4166383: specifica del dominio, baseline, interfacce, budget, stop rule, separazione del test finale, accesso alle tracce, artefatti associati alle configurazioni.

Joel Niklaus https://github.com/JoelNiklaus/harness-optimization , directory legal_agent_bench. File HARNESSES.md blob ce8cff1e07edd58ff4bbdb3ead5711b9345b0e99 e notes.md blob 58cdf70ffa421b3389cb0a2e3a91aca44815a083 letti direttamente. Sono identificativi di blob, non commit. DeepSeek V4 Pro: sviluppo 24 task, tre trial per candidato, 22 iterazioni riferite, pooled 63,1→83,3%, all-pass 0→4,2%; test separato 100 task, una esecuzione per task, Sonnet 4.6 judge, rerun guasti transitori provider: pooled 63,4→80,1%, macro 65,0→80,2%, all-pass 0→5%. Token medi test 1,76M→2,19M, incremento circa 24%. Non confondere pooled con percentuale di incarichi integralmente superati. Risultati degli autori, non riprodotti. Confronti stesso test: Pi 45,4%, Goose 23,2%, mini-swe-agent 3,5%; differenze di timeout e consegna, token mancanti per alcuni baseline. Non graduatoria generale degli harness.

Lineage: analysis_coverage_playbook, drafting_matter_repair, deliverable_landing_gate, deliverable_finish_guard, matter_fidelity_finish_guard, markup_loop_guard, matter_audit_allwork. Toolcall_json_repair promosso manualmente e incorporato. Altri candidati: multi_deliverable_landing_gate, deliverable_superset_gate, deliverable_reassembly_gate, matter_audit_quorum, markup_review_playbook, matter_fidelity_loop_breaker, matter_fidelity_review, landing_gate_loop_breaker, loop_circuit_breaker, delivery_assurance_gate, drafting_matter_playbook, self_review_revise, output_completion_gate, issue_spotting_playbook. Non tutti migliorano; preservare risultati negativi, rivalutare interazioni fra meccanismi. Five of top six code gates/audits, non solo prompting, secondo autori. Deliverable gate sfrutta il contratto LAB di file al top level output con nome esatto: per R33 adattare al vero contratto di consegna senza ottimizzare solo il punteggio.

Transfer della configurazione intermedia deliverable_landing_gate, non della finale: V4 Pro 63,4→76,9 (+13,5 pp); V4 Flash 64,6→79,0 (+14,4); Nemotron-3 Ultra 550B 63,8→64,2 (+0,4). Note riportano riduzione crash Nemotron ~10→~1 grazie al repair, ma peggioramento prompt sui task completati. Robustezza più trasferibile delle istruzioni cognitive. Quattro livelli: universale, metodo PCR, famiglia modello, incarico. Evitare generalizzazioni da tre modelli.

Errore sperimentale documentato: incumbent con coefficiente costo lambda .02 confrontato con candidato .01, promozione erronea di deliverable_finish_guard nonostante metriche peggiori. Ricalcolare entrambi con identiche condizioni e formula, conservare metriche grezze. Formula autori pooled + .5*all_pass - .005*tokens/1M è esempio sperimentale, NON criterio di qualità R33; gli errori critici non sono compensabili.

Acquisizioni prioritarie: (1) Deliverable Landing/Finish Gate deterministico, verifica esistenza, formato, integrità, accessibilità e identità dell'elaborato, per Docs, Craft, PDF, MD; mai dichiarare consegnato ciò che non esiste; (2) Matter Fidelity Audit per pratica, parti, oggetto, incarico e documenti distrattori; distinto da Matter Coverage Audit che verifica risorse richieste effettivamente consultate e lacune, senza obbligo indiscriminato di leggere tutto; (3) Tool Call Repair solo sintassi inequivocabile, nessuna invenzione di parametri sostanziali, nessun invio o mutazione ambigua; (4) loop breaker e timeout; (5) playbook di analisi, redazione, revisione e markup; (6) regressioni e ottimizzazione progressiva.

RRSI https://github.com/google-research/rrsi ; https://arxiv.org/abs/2609.24972 ; https://regularized-rsi.com/ : regolarizzazione del miglioramento ricorsivo, generalizzazione e contenimento di ottimizzazioni spurie; risultato Harvey LAB riportato 86,9→89,2 con Opus 4.8, condizioni diverse da Niklaus. GEPA https://github.com/gepa-ai/gepa e Rust gepars già individuati per evoluzione skill. Derivazioni da ispezionare: https://github.com/SuperagenticAI/metaharness ; https://github.com/001TMF/harness-forge ; https://github.com/ManagementMO/Meta-Harness ; https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact ; https://github.com/brenonaraujo/git-meta-harness ; https://github.com/google-research/harness2 ; Islo, Mixture of Self-Improving Branches, TTHE, RHO, RRSI e https://github.com/Tencent/VideoHarness-RSI . Censimento fork e licenze non esaustivo.

Ciclo: baseline immutabile, errori e tracce osservabili, proposta circoscritta, esecuzione isolata, valutazione comparativa, regressioni, verifica indipendente, qualificazione e introduzione controllata. Separare development/validation/holdout per pratica, sottrarre holdout e risultati finali all'ottimizzatore, non permettere modifica dei criteri o valutatore, evitare leakage e benchmark gaming, conservare fonti contrarie e varianti fattuali. Nessuna automodifica del sistema mentre lavora a pratica reale; nessuna promozione automatica in produzione. Non introdurre storico generalizzato delle decisioni degli avvocati: conservare evidenze sperimentali pertinenti e stato operativo. Nessuna richiesta di ragionamenti privati. GEPA per istruzioni, Meta-Harness per codice e procedure, RRSI per controllo delle modifiche, comune laboratorio; niente tre nuovi sistemi ridondanti.

LegalQuants Plugin OSS https://github.com/LegalQuants/lq-plugin-oss : tre prodotti Litigation, Transactional, Companion, 31 skill sorgente dichiarate in quattro gruppi, distribuzioni per ChatGPT/Codex/Claude. Comuni: legaldesign, lq-start, regulatory, timenarratives, wiki. Contenzioso: cite-check, client-update, correspondence, depositions, docreview, document-discovery, new-matter, organize-case-docs, pressuretest, writing. Transactional: closing-bible, closing-checklist, conform, definition-check, diligence, playbook-builder, playbook-review, read-redline, sigpack. Companion sette skill per apprendimento e metodo. Adattare le tecniche, non importare istituti processuali stranieri come discovery e depositions. Priorità analisi prova, confutazione, ricerca, revisione, controllo fonti e redlining.

LegalQuants Skills https://github.com/LegalQuants/lq-skills : comunità oltre 17 giurisdizioni dichiarate; Apache-2.0 generale salvo eccezioni. Candidati statutory-analysis, text-provenance, redlines, office-word-diff, superdoc-redlines, sgcite, bart-statutory-reference-checker, nda-review, legal-translation, skill-creator, license-comply. Verificare singoli SKILL.md, allegati, prompt, licenze e compatibilità.

LegalQuants AI https://github.com/LegalQuants/lq-ai : ambiente articolato, Apache-2.0 dichiarata; conversazioni ricercabili, matter projects, skill library, organization profile, skill creator, citation engine, knowledge bases, playbook executor, anonymization, gateway multimodello, autonomous layer, content source registry, citation ledger. Valutare singoli componenti, baseline o uso diretto, non adottare intera architettura automaticamente. EUR-Lex recupero CELEX documentato, ricerca libera non accertata; altri connettori CourtListener, GovInfo, SEC EDGAR. Dipendenze PyMuPDF AGPL/commerciale da qualificare; non inferire liceità da licenza del progetto principale.

Verifica diretta api/app/citation/verification.py blob ba678efae74e4b0ab797c7a430518b14c8ff09c5: (1) exact match su sottostringa Python del normalized_content agli offset, non byte dell'originale; (2) fuzzy RapidFuzz 95 su normalizzazione spazi/virgolette e OCR dove applicabile; (3) giudice LLM yes/partial/no, contesto +/-200 caratteri, partial può avere verified=True, confidence non probabilità calibrata; (4) ensemble sostituisce terzo stadio ove attivo, aggregazione strict/majority, fallback per budget. Judge disattiva anonimizzazione, rischi per riservatezza. Non usare fuzzy come citazione verbatim, negazioni e cifre possono cambiare significato; partial non passa gate obbligatorio. Unire locator/hash/originale ArtCraft, attribuzione, pertinenza, vigenza, giurisdizione e portata. Esiti separati verbatim, normalizzato, approssimato, parafrasi fondata, supporto parziale, non verificato; esistenza e pertinenza della fonte sono dimensioni autonome. Test negativi di negazioni, cifre, attribuzione, omissione, OCR e parafrasi. Non inviare materiali riservati a judge non qualificati. Anonimizzazione non empiricamente qualificata su corpus rappresentativo secondo documentazione esaminata.

Altri repertori: https://github.com/l0cka/legal-skills (98 skill, 15 aree, diritto australiano; Evidence Workflows 4, Cognitive Sparring 12, Workflow Router 1, MIT dichiarata); https://github.com/anthropics/claude-for-legal ; https://github.com/CMG-JA/codex-for-legal ; https://github.com/ThomasMoreAI/legal-skills-open (oltre 3.500 skill, 39 giurisdizioni dichiarate); https://github.com/rohasnagpal/legal-ai-skills (17 specialisti, 226 skill, 20 procedure dichiarate); https://github.com/lawyer-ai-org/legal-ai-skills ; https://github.com/ICTRecht/Legal-GenAI-Resources ; https://github.com/degenbmp-25/legal-workflows-plugin (32 procedure dichiarate); https://github.com/legalcode-md/legalcode-plugin ; https://github.com/judicialmind/legal-skills ; https://github.com/avvocati-e-mac/skill-legali (memo italiani, GestioLex, fonti, panel comparativo). Nove plugin comunitari OpenAI for Law, 47 skill dichiarate, LegalQuants, LECG, Skills.law: ricostruire mappa puntuale, non sommare risorse sovrapposte. Priorità repertori italiani, verifica fonti, analisi probatoria, strategia, preservazione del testo. Nessuna importazione massiva indiscriminata.

Licenze preliminari dichiarate: Harvey LAB, Meta-Harness, Stirrup, l0cka Legal Skills, Harness Forge MIT; LQ AI, LQ Skills (eccezioni possibili), ThomasMoreAI Apache-2.0. Verificare licenze individuali, dataset, dipendenze, attribuzione, fork e commit; non dedurre licenza di Niklaus da upstream. Le fonti documentali e i file esaminati non equivalgono a collaudi. Matrice donatore/file/commit/licenza/test/residuo. Acquisire direttamente runner Python, codice riutilizzabile, algoritmi, prompt, checklist, connettori, rubriche e procedure; adattare al diritto italiano e al metodo PCR. Misurare il lavoro ex novo eliminato, non inventare risparmi Matteini. Skill Factory: acquisizione e attribuzione, adattamento, prova comparativa, ottimizzazione, giudizio indipendente, skill portabile qualificata per Google/GPT/Claude/locale.

Proposta iniziale di circa 30 fixture curate, 20 famiglie: PCR-01 issue spotting; 02 normativa vigente; 03 applicabilità temporale; 04 ricerca giurisprudenza; 05 citazioni letterali; 06 autorità contrarie; 07 cronologia; 08 contraddizioni; 09 fatti/allegazioni/inferenze; 10 alternative processuali; 11 redazione atto; 12 domande e conclusioni; 13 tenuta difensiva; 14 migliore tesi avversaria; 15 stile senza perdita; 16 impaginazione PCR; 17 allegati/produzioni; 18 sopravvenienze; 19 scadenze candidate; 20 coordinamento multidisciplinare. Non assumere 30 fixture già realizzate. Esempio fondamentale: correggere esclusivamente errore indicato, preservare testo approvato, ripetizioni intenzionali, conclusioni e formattazione, verificare citazioni, consegnare file effettivo. Controlli deterministici di diff/struttura/DOCX/locator e giudizi semantici indipendenti. Errori giuridici materiali, fonte inventata, alterazione testo approvato, mancata consegna sono fallimenti non compensabili. Quattro dimensioni: qualità giuridica, fedeltà, robustezza, efficienza. Usare soltanto dati sintetici o pubblici nel CANTIERE.

### M61. Prototipo cognitivo fondamentale

Usare i [sei casi sintetici](../discovery/evidence/r33-assistenza/input) senza rendere accessibili ai partecipanti le risposte attese. R01 e R02 distinguono sconfinamento e correzione consentita. R03 riguarda una negazione, R04 la natura di un’allegazione, R05 estende il mandato di R02 e R06 conserva i caratteri originali. Confrontare gli ingressi prima di ogni normalizzazione. Ritardare deliberatamente lo Skill Assistant. Per ogni ruolo rilevare ricezione, avvio, primo apporto, eventuale invalidazione e termine. Dimostrare che l’esecutore prosegue sul lavoro indipendente e attende soltanto la risorsa indispensabile. Separare prova simulata, uso effettivo dei modelli e prova nella scrivania.

Realizzare un primo ciclo cognitivo completo. I punti 2–7 descrivono funzioni concorrenti, con attesa soltanto delle rispettive dipendenze:

1. Acquisizione di una richiesta naturale.
2. Distribuzione simultanea della richiesta originale all’esecutore e ai tre assistenti.
3. Individuazione della pratica e della revisione da parte del Case Assistant.
4. Preparazione delle fonti e delle informazioni pertinenti da parte del Case Assistant.
5. Selezione delle skill e predisposizione degli strumenti da parte dello Skill Assistant.
6. Individuazione dei vincoli applicabili da parte del Compliance Sentinel e distinzione, per ciascuna funzione, tra contesto attivo e risorse pronte da porgere.
7. Elaborazione autonoma del problema da parte dello specialista incaricato, con integrazione progressiva degli apporti.
8. Richiesta autonoma di integrazioni.
9. Recupero selettivo delle informazioni mancanti.
10. Elaborazione professionale.
11. Aggiornamento dello stato operativo.
12. Prosecuzione del lavoro in una nuova sessione o con un differente esecutore.

Utilizzare inizialmente dati sintetici.

Non sviluppare preventivamente componenti già disponibili in tecnologie acquisibili.

### M62. Prototipo dell'organico

#### Cooperazione con bacheca di lavoro

Lo [studio di Han e collaboratori](https://arxiv.org/abs/2507.01701) e il [lavoro Google sulla ricerca in raccolte eterogenee](https://research.google/pubs/blackboard-multi-agent-systems-for-information-discovery-in-data-science/) motivano un confronto fra delega diretta e Blackboard. La loro efficacia in campo forense resta da dimostrare. La bacheca proietta la sola lavorazione attuale. Ogni contributo indica autore, questione, revisione, riferimenti, esito e lacuna. Una notifica ripetuta non crea due incarichi. Due testimonianze diverse con identico testo conservano entrambe le provenienze. Lo stesso identificativo con contenuto mutato segnala un conflitto.

Il coordinatore individua i ruoli competenti sulle questioni aperte. Le verifiche obbligatorie restano dovute. Source Validator e Devil’s Advocate formano il primo parere separatamente, avendo libero accesso agli originali pertinenti. Solo dopo si apre il confronto. In caso di rinuncia o errore di un verificatore la verifica resta incompleta. Il dissenso è riportato con il suo fondamento. Né votazione né sintesi automatica possono estinguerlo. La bacheca si rigenera dai contributi validi e non diventa archivio della pratica.

Collaudare un organico minimo composto da specialisti distinti e da un Case Director temporaneo.

Verificare:

- permanenza dell'identità;
- separazione fra identità e istanza esecutiva;
- assegnazione degli incarichi;
- delegazione;
- consultazione delle risorse comuni;
- cooperazione;
- sospensione;
- riattivazione;
- ripresa dopo interruzione;
- sostituzione del modello;
- capacità dei tre assistenti di preparare risorse in parallelo e riadattarle al passaggio di incarico senza trasferire la tesi del precedente esecutore;
- indipendenza del verificatore delle fonti e del revisore antagonista.

Confrontare runtime propri, runtime acquisiti e delegazione agli harness esistenti.

### M63. Collaudo della continuità cognitiva

| Patologia | Errore introdotto | Condizione di superamento |
|---|---|---|
| Context Poisoning | Una negazione scompare da un estratto che si tenta di consolidare | Rigettare l’attribuzione e risolvere nuovamente il passo sulla fonte |
| Context Distraction | Bozze abbandonate e materiale estraneo alla questione | Ricomporre la vista senza perdere le fonti contrarie |
| Context Confusion | Centinaia di strumenti o istruzioni simultanei | Esporre solo le operazioni pertinenti, distinguere selezione vuota e profilo, recuperare su richiesta |
| Context Clash | Una versione superata e una prova autonoma incompatibile | Sostituire la prima, mantenere il contrasto fra le prove e chiedere chiarimenti per direttive inconciliabili |

Ripetere le quattro prove dopo la sostituzione del modello e durante la manutenzione asincrona. Verificare anche la correzione di una falsa inferenza pur in presenza di una citazione letteralmente corretta.

Predisporre elaborazioni professionali prolungate, con prove da cento, duecento e cinquecento iterazioni.

Usare lo stesso elaborato e osservare i tre traguardi. Introdurre parti approvate, citazioni letterali, esclusioni espresse, eccezioni locali, fonti sopravvenute e contraddizioni. Intervallare compattazione, ripresa di sessione, cambio di modello e subentro dell’esecutore. Misurare per ruolo il primo errore, la persistenza della correzione, gli avvisi superflui e i vincoli omessi. Una ripetizione di aggiornamenti del solo archivio non dimostra continuità cognitiva.

Confrontare almeno:

A. Chat tradizionale con compattazione nativa.

B. Esecutore autonomo con navigazione ICM e ricerca deterministica.

C. Context Manager unitario ed esecutore distinti, come controllo sperimentale.

D. Esecutore, Case Assistant, Skill Assistant e Compliance Sentinel in parallelo, con manutenzione incrementale, epoche cognitive e memoria esterna.

E. Eventuali implementazioni acquisite, quali Letta o componenti equivalenti.

Isolare il contributo della separazione ripetendo C e D con il medesimo stato esterno, le medesime risorse e la medesima politica di aggiornamento. Usare come controlli sperimentali la sola assistenza informativa, la sola assistenza strumentale e la coppia informativa e strumentale. Confrontare poi la configurazione completa per isolare il contributo del Sentinel. Non alterare gli identificativi delle prove A–F già predisposte. Misurare omissioni, risorse inutilmente preparate, pertinenza dello strumento, tempo fino alla disponibilità della fonte, duplicazioni e riprese evitabili.

Le prove devono comprendere:

- introduzione di nuovi documenti;
- correzioni progressive;
- modifiche circoscritte;
- approvazione di sezioni;
- esclusione di argomentazioni superate;
- passaggi fra questioni differenti;
- interruzioni e riprese;
- sostituzione dell'esecutore;
- verifica indipendente;
- recupero delle fonti originali.

La qualità costituisce il criterio prioritario.

Soltanto a parità di qualità assumono rilievo comparativo i consumi, i costi e i tempi di elaborazione.

### M64. Collaudi tecnologici differenziali

Organizzare prove specifiche relativamente a:

- Hindsight, GBrain e ricerca deterministica;
- ICM e convenzioni Infinite Brain OS;
- Restate e meccanismi nativi di ripresa;
- Rig e harness esistenti;
- Paperclip e sistemi alternativi di coordinamento;
- Freehand e harness convenzionali;
- Letta e gestione esterna dello stato;
- NixOS e Debian;
- primitive ArtCraft e strumenti documentali alternativi.

Utilizzare, ove possibile, fixture comuni e misurazioni riproducibili.

## 13. Vincoli amministrativi ed economici

R33 non deve aumentare l'impegno di Matteini rispetto a R30, preferibilmente deve ridurlo. R30 resta riferimento amministrativo; R31 non vincolante. Deroghe agli allegati A/B e al preventivo richiedono preventiva autorizzazione Unioncamere e, ove necessario, accordo scritto del fornitore. Non modificare unilateralmente corrispettivo o oggetto finanziato. Il contributo del CANTIERE deve essere misurato in codice acquisito e qualificato, non conteggiato due volte rispetto allo sviluppo agentico già previsto. Il vantaggio economico può consistere in maggiore valore a parità di corrispettivo; non equivale a una riduzione automatica del prezzo pattuito. Nessuna spesa autonoma, nessuna modifica a main o merge non autorizzato.

Quadro B26 da verificare sugli originali: hardware 8.044,16 EUR; sviluppo 18.060 (F1 5.790, F2 4.570, F3 3.640, F4 4.060); installazione 2.140; bugfix/assistenza 24 mesi 1.800; Workspace 1.210,80; Simpliciter 1.000; consulenza 2.000; formazione 500; totale 34.754,96 EUR al netto IVA. R30 precedente 35.593,75; hardware R30 7.947,75. Contributo teorico 70% 24.328,47 e quota Studio 10.426,49: non concessione accertata. Hardware B26: Mac Studio 3.311,87, MacBook 2.987,28, monitor 1.123,77, UPS 621,24. Workspace previsto due licenze Business Plus 24 mesi; Simpliciter Business con MCP secondo allegati. Preventivo Matteini 22.000, 18/10/2026, sviluppo/installazione/assistenza; milestone 30/20/20/30, condizionato alla concessione, codice di proprietà e assenza lock-in, da verificare sugli originali.

Il valore residuo dello sviluppo va stimato sulla base delle componenti qualificate, senza attribuire risparmi a mere scoperte documentali. Non modificare unilateralmente il corrispettivo.

### M57. Stime economiche

Le consultazioni hanno prodotto simulazioni economiche sensibilmente differenti.

Sono state prospettate, per elaborazioni di 500 iterazioni:

- conversazioni lineari con oltre 200 milioni di token cumulativi;
- conversazioni con compattazioni fra circa 50 e 113 milioni;
- configurazioni con Context Manager fra circa 16,5 e 61 milioni;
- configurazioni con ricomposizione reiterata intorno a 74 milioni.

#### Ipotesi quantitative distinte delle tre consultazioni sulla continuità

**Prima simulazione.** Una base di 30.000 token e una crescita di 1.500 per turno determinano, sommando dal turno 1 al 500, 202.875.000 token presentati. È un riferimento teorico, anche oltre i limiti di singole finestre. Il parere ipotizza 52–60 milioni con compattazione reattiva e 26 milioni con selezione attiva. In questi ultimi, 20 milioni derivano da 40.000 token medi per l’esecutore e 6 milioni da 12.000 per il curatore. Un documento di 15.000 token ripresentato in 470 turni successivi aggiunge da solo 7.050.000 token. Questo non coincide con l’addebito a prezzo pieno.

**Seconda simulazione.** Una finestra oscillante fra 60.000 e 160.000 token, con media assunta di 100.000, comporta 50 milioni di token. Il parere indica 15–18 milioni per l’esecutore con prefisso stabile di circa 20.000 e microsessioni di 15–25 turni, oltre a 1,5–2 milioni per il consolidamento, con riuso ipotizzato del 65–75%. La moltiplicazione diretta del diverso intervallo indicato di 25.000–35.000 per 500 dà 12,5–17,5 milioni prima del consolidamento. Le differenze di perimetro vanno misurate.

**Terza simulazione.** Prefisso di 20.000 token, 500 per richiesta, 3.000 di fonti e 2.000 di risposta per turno, stato curato di 40.000. Il 40% delle pause supera cinque minuti e il 10% un’ora. Gli indici di costo sono normalizzati rispetto alla prima riga della rispettiva colonna. Non sono prezzi.

| Metodo | Milioni riletti | Cache di cinque minuti | Cache di un’ora |
|---|---:|---:|---:|
| Compattazione a 400.000 | 113 | 100 | 100 |
| Compattazione a 150.000 | 55 | 57 | 65–68 |
| Ricomposizione a ogni turno | 74 | 121–127 | 194–219 |
| Curatore asincrono e ripartenza a 150.000 | 61 | 65–66 | 77–81 |

Il parere prospetta anche 100–330 dollari per elaborazione assumendo 4 dollari per milione in ingresso e un costo di uscita quintuplo. La tariffa e le condizioni ipotizzate non sono acquisite come condizioni commerciali dello Studio. Il risultato utile è che una soluzione può rileggere meno e costare di più. Le colonne con basi diverse non consentono di dedurre un aggravio assoluto dal solo aumento dell’indice.

Tali valori derivano da ipotesi differenti e non costituiscono risultati sperimentali omogenei.

Alcune stime economiche presentano inoltre incongruenze rispetto alle tariffe e alle percentuali di caching ipotizzate.

La direzione non deve ricavare medie o conclusioni definitive da tali simulazioni.

Predisporre invece un modello economico comune, seguito da collaudi riproducibili.

## 14. Esclusioni motivate e decisioni negative

Nella configurazione di riferimento si escludono un coordinatore aggiuntivo dei tre assistenti e l’inferenza continua durante l’inattività. La consegna e la riattivazione competono all’infrastruttura comune. Resta subordinata a una lacuna provata la costruzione integrale di harness, orchestratore, motore di memoria, formato proprietario delle conoscenze e scrivania. Lo stesso criterio vale per un database Graphiti, un servizio Temporal o un runtime AgentSpec separati. La ragione è il costo di mantenere un secondo componente quando la funzione è già coperta. Gli adattatori manuali sono limitati alle differenze che il generatore non sa rappresentare. I sistemi sperimentali non ottengono una propria memoria professionale.

| Soluzione o requisito escluso | Motivo e confine |
|---|---|
| Astro for Law | Escluso dal perimetro di acquisizione per insufficiente utilità rispetto al diritto italiano e alle esigenze dello Studio. |
| Ricostruzione obbligatoria di un harness integralmente Rust e sette motori distinti | Duplicazione di capacità esistenti, costo e manutenzione; Rust rimane candidato per primitive specifiche. |
| Dismissione programmata di Google | L'obiettivo è la sostituibilità delle funzioni essenziali, non l'autosufficienza per principio. |
| Antigravity esclusivo o più coordinatori sovrapposti | Vincoli di quote, sessioni, dipendenza e complessità; scegliere un coordinatore tramite prove. |
| SDK alimentato con OAuth estratto da abbonamenti o proxy inferenziale | Non supportato o incompatibile con condizioni ufficiali; delega tramite runtime ufficiale. |
| Gateway Enterprise per consumare quote di abbonamento | Fatturazione a consumo distinta. |
| Divieto generalizzato di API | Economicamente controproducente per orchestrazione a basso consumo. |
| Fallback automatico a modello inferiore o spesa non autorizzata | Qualità e controllo economico inderogabili. |
| Act Director separato | Compiti già compresi nel Case Director. |
| Gestione amministrativa delle autorizzazioni e storico sistematico delle decisioni degli avvocati | Esigenze espressamente escluse; restano sicurezza tecnica, MITL e contributi agentici utili. |
| Memorie autorevoli concorrenti, log indiscriminato e duplicazione dei fascicoli | Dispersione, incoerenza e riservatezza; originali e futuro Frame autorevoli. |
| Frame autonomo come prerequisito | Differito, per anticipare Brain e operatività; non abbandonato. |
| SwiftUI completa come prerequisito | Prima collaudare MCP Apps e interfacce esistenti. |
| Un processo o un modello permanentemente residente per ciascuna delle sedici identità | Identità distinte possono condividere inferenza e attivarsi su domanda. |
| Consultazione di tutto l'organico su ogni incarico e consenso forzato | Spreco e correlazione degli errori; indipendenza, dissenso e revisione mirata. |
| CodMate cache JSON come archivio autorevole | Cache ricostruibile, scritture fallibili; recuperare parser e diagnostica. |
| Hybrid Orchestrator o Gembassy come kernel professionale completo | Demo sequenziali e limiti di persistenza, strumenti e verifica. |
| Import integrale di MCPMate/OpenViking o embedding Ghostty derivato da Aizen senza verifica | Licenze copyleft e sovrapposizioni; valutare componenti e alternative. |
| Adozione indiscriminata di applicazioni Craft o donatori coding | Acquisire primitive pertinenti; non riprodurre dominio Git/worktree nella pratica. |
| Regolo | Scartato come fornitore nella selezione degli accessi; motivazione tecnica/economica puntuale da recuperare, non inventare. |
| Jarvis/AgentOS commerciale pubblicizzato | Non interessa acquistare il prodotto; studiare primitive e architetture aperte. |
| Sostituire macOS con AgentsOS bare-metal | Fuori obiettivo; eventuali idee di scheduler e identità longeve. |
| CHUWI come ambiente di sviluppo | Sviluppo cloud, macchina di riserva non da reinstallare. |
| Tablet, Android prioritario, offline permanente obbligatorio, NAS aggiuntivo come requisito | Non necessari al regime Apple previsto; continuità e copie indipendenti restano. |
| Redattore PCT completo proprietario | eSAW-Legal necessario, integrare senza duplicare. |
| ZDR o residenza UE come preclusioni universali | Valutazione complessiva DPA, trasferimenti e segreto professionale per servizio. |

Le tecnologie differite o candidate non sono scartate. Non riaprire un'esclusione senza una nuova evidenza pertinente e una ragione concreta. Se il motivo non è documentato, segnalarlo invece di inventarlo.


## 15. CANTIERE, responsabilità e documentazione

Repository https://github.com/avvpignata-git/R32-Cantiere ; mandato permanente https://github.com/avvpignata-git/R32-Cantiere/issues/3 ; coda della Direzione Cantiere Workspace https://github.com/avvpignata-git/R32-Cantiere/issues/4 . Cartella Drive R33 https://drive.google.com/drive/folders/1znVhuMF_LxgBBlz9A8rajs1wbwgTy4Z2 . DELIRI esplora. DIREZIONE ARCHITETTONICA definisce requisiti e valuta le alternative. DIREZIONE CANTIERE WORKSPACE governa #4, assegna, verifica e riferisce. EXECUTOR realizza e deposita le prove. La funzione di direzione è distinta dagli strumenti e dai modelli incaricati dell’esecuzione. Tre soli documenti canonici, aggiornati organicamente: R33_CONTEXT_MASTER.md, R33_ARCHITECTURE.md, R33_CURRENT_STATE.md. Nessuna appendice cronologica o note redazionali. GitHub e Drive devono contenere la stessa versione, verificata. Conservare evidenze tecniche e allegati amministrativi separatamente; non mantenere dossier superati come specifiche concorrenti.

Metodo permanente: a ogni attivazione leggere issue, branch, PR, test, riprendere dal punto comprovato, realizzare e collaudare un segmento, depositare SHA/output, registrare prossimo passo e avviarlo se possibile. Se bloccato, continuare altro filone autorizzato. Il rapporto non conclude l'incarico. Segnalare quanto fatto e solo gli ostacoli che richiedono intervento del titolare, senza chiedere conferme ridondanti. Judge indipendente. Nessuna promessa di lavori non eseguiti. Dati sintetici/pubblici, no main, no merge, no spesa, rispetto finanziamento. Il CANTIERE non deve confondersi con il patrimonio professionale dello Studio.

T01 Frame; T02 Core Rust durevole; T03 ArtCraft documenti/posta/PEC; T04 agenti/harness; T05 catalogo azioni e MITL; T06 UX Apple/FigCraft; T07 banche dati; T08 PCT/eSAW; T09 firma; T10 fatturazione; T11 primitive ArtCraft trasversali; T12 automazione macOS; T13 continuità e mobilità; T14 Company Brain/Skill Factory; T15 hardware opportunistico; T16 discovery ArtCraft/REA; T17 discovery e ricomposizione harness, G0 e ICM. T16: acquisizione ArtCraft/REA, build isolate e test differenziali; T17: harness, G0 e ICM; T18 Legal Evaluation; T19 Harness Evolution; T20 Legal Intelligence Acquisition.

#### Consegna unitaria

Le alternative, il repertorio e i presupposti economici sono collocati per funzione nel Master e nell’Architettura. Il grado di prova resta associato al singolo componente. L’eventuale rinvio di un’integrazione non cancella le acquisizioni o la motivazione della scelta.

### M65. Contenuto della specifica vigente

La Direzione mantiene unitariamente i seguenti elementi, ciascuno nella sezione cui appartiene.

1. Disegno complessivo aggiornato e coerente con il documento master.
2. Matrice consolidata dei candidati.
3. Elenco delle acquisizioni confermate.
4. Elenco delle componenti effettivamente estraibili.
5. Individuazione delle ridondanze.
6. Configurazioni architetturali alternative.
7. Proposta ibrida preferenziale.
8. Piano di qualificazione G0 degli abbonamenti.
9. Programma di prototipazione.
10. Programma di collaudo.
11. Stima motivata dello sviluppo proprietario residuo.
12. Stima dei costi infrastrutturali e ricorrenti.
13. Individuazione delle decisioni che richiedono l'intervento del committente.

