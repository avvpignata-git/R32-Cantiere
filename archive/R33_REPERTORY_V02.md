R33
Architetture concorrenti e repertorio tecnologico
8 dicembre 2026
1. Architetture del prodotto
Le configurazioni comprendono sistemi completi, varianti e paradigmi parziali. Le tecnologie elencate sono alternative da qualificare, non dipendenze da installare cumulativamente.


Architettura
	Principio e tecnologie
	Sottosistemi assorbibili
	Limiti e questioni discriminanti
	A01 – Core transazionale deterministico
	Rust, Axum, Tokio, SQLite/WAL, Python e TypeScript; MCP; autorità centrale, eventi, proiezioni e outbox.
	Controllo esplicito di stato, incarichi, autorizzazioni ed effetti.
	Quantità di codice proprietario, evoluzione dello schema, persistenza delle attività e costo di manutenzione.
	A02 – Frame-Native Cognitive OS
	Frame come fascicolo cognitivo permanente; grafo temporale, fonti, relazioni, dipendenze, attività e proiezioni; grit, CozoDB, CortexDB o XTDB come candidati.
	Ricerca, navigazione relazionale, invalidazione delle analisi e coordinamento sullo stato condiviso.
	Distinguere archivio probatorio, stato autorevole e memoria ausiliaria. Bitemporalità non implica automaticamente invalidazione.
	A03 – Actor-Frame Cognitive OS
	Attori permanenti e Case Director temporaneo; BEAM/OTP, Hail, Restate, Orleans; Osaurus, MicroClaw e Plasmite come candidature complementari.
	Supervisione, isolamento logico, messaggistica e gestione del ciclo di vita.
	Persistenza degli attori distinta dalla durabilità degli effetti; non duplicare mailbox, journal e scheduler.
	A04 – Nucleo dichiarativo reattivo
	Elixir/OTP, Ash, Reactor, AshStateMachine, AshEvents, AshPaperTrail, AshPostgres/AshSqlite, Oban e Jido; LiveView.
	Risorse, policy, API, macchine a stati, workflow, proiezioni e interfaccia.
	Scelta del database, integrazione Apple, dipendenze dalle estensioni, isolamento dei tool e adattatori nativi.
	A05 – Cortex differenziale e neurosimbolico
	Datalog, Ascent, egglog, FlowLog, Differential Dataflow, DBSP/Feldera; grafo bitemporale e inferenza incrementale.
	Propagazione delle conseguenze, ricalcoli selettivi, dipendenze e interrogazioni simboliche.
	Gestione delle cancellazioni, provenienza, contraddizioni, aggiornamenti temporali e costo della materializzazione.
	A06 – Kernel simbolico estensibile
	Rust, Wasmtime/WIT, Ascent o Datalog, Catala, Cedar, BAML, LLGuidance; moduli e capacità dichiarate.
	Plugin, validazione dei contratti, regole ed elaborazioni isolate.
	WASM non sostituisce ogni sandbox; maturità delle integrazioni, accesso MLX/Metal e correttezza semantica da provare.
	A07 – Database come infrastruttura computazionale
	SpacetimeDB, Convex, XTDB, DBOS; PostgreSQL con Absurd o pg_durable; ElectricSQL come eventuale sincronizzazione.
	Persistenza, sottoscrizioni, proiezioni reattive e incarichi durevoli.
	Alternative, non componenti cumulativi. Valutare embedded contro server, transazioni, effetti esterni e costi.
	A08 – Sistema operativo agentico
	OpenFang, AgentOS/AIR, AgentScope, openJiuwen AgentOS, DeepSeek Harness/Cordis, AIOS.
	Sessioni, tool, capacità, routing, workflow, team e memoria riutilizzabili.
	OpenFang upstream risultava archiviato nella verifica precedente; verificare fork e manutenzione. Sessione persistente non equivale a transazione autorevole.
	A09 – Apple Native
	SwiftUI, App Intents, Spotlight, XPC, GRDB, AnyLanguageModel, Hail, Foundation Models, MLX.
	Shell, accesso ai dispositivi, inferenza locale, API cognitive e integrazione con macOS/iOS.
	Runtime durevole, compatibilità dei backend, separazione autorità/tool, distribuzione firmata e test Apple-specific.
	A09a – Ibrido Apple/BEAM
	SwiftUI e XPC con Elixir/OTP e Ash.
	Shell nativa e dominio dichiarativo supervisionato.
	Confine interprocesso, durabilità e costo del ponte.
	A09b – Ibrido Apple/Restate
	SwiftUI, AnyLanguageModel e Restate Virtual Objects.
	Shell nativa e incarichi durevoli indirizzabili.
	Server aggiuntivo, SDK, transazioni ed effetti incerti.
	A09c – Ibrido Apple/AgentScope
	SwiftUI, AgentScope, ReMe, OpenJudge, Apple Container.
	Shell nativa e toolkit agentico componibile.
	Dipendenze Python, isolamento, memoria e contratto tra runtime.
	A10 – Compilatore delle intenzioni
	DSL tipizzato, Cangjie Magic, Pacta come riferimento concettuale, CUE/Nickel, Cedar, Quint, BAML.
	Validazione preventiva dei piani, policy, dipendenze e operazioni autorizzate.
	Pacta di ByteDance non è Pacta.Protocol; non assumere disponibilità di un compilatore general-purpose. Verifica sintattica non prova correttezza professionale.
	A11 – Blackboard persistente
	Object Prevalence, journal/snapshot, Linda/Tuple Spaces, GOAP, behavior trees, stigmergia.
	Attivazioni emergenti, pianificazione e memoria di stato condivisa.
	Terminazione, oscillazioni, starvation, duplicazioni, budget, transazioni e autorità.
	A12 – Ambiente autoriflessivo
	Glamorous Toolkit/Pharo, Unison, Ash, rappresentazione ispezionabile e strumenti moldable.
	Viste, strumenti, competenze e analisi dell'architettura evolvibili.
	Maturità, portabilità, isolamento, stabilità del formato e promozione governata.
	A13 – Kernel minimale verificabile
	SQLite, journal canonico, Salsa/Datalog, Cedar, WASM, Datastar, MadSim.
	Accorpamento di persistenza, invalidazione, governo e UI leggera.
	Riduzione del codice solo ipotizzata; verificare carico delle qualificazioni e integrazioni.
	A14 – ECS relazionale
	Bevy, Flecs, EnTT, Arch, Legion; journal e store transazionale separato ove necessario.
	Composizione delle entità, query, osservatori e parallelizzazione.
	Non offre nativamente ACID, bitemporalità, autorizzazioni o sincronizzazione durevole. Confrontare con database reattivo.
	A15 – Grafo computazionale incrementale
	DICE/Buck2, Salsa, Skyframe, Dagger/Nix; chiavi tipizzate, dipendenze dinamiche ed early cutoff.
	Ricalcolo selettivo e riuso governato di risultati; medesimo paradigma per prodotto e sviluppo.
	Output LLM non puri; invalidazione per fonte, regola, modello, riesame e aggiornamenti esterni.
	A16 – Kernel sincrono dichiarativo
	Lustre, Zelus, SCADE; reti di Petri come strumento di modellazione.
	Transizioni, regole temporali e processi dichiarativi.
	Paradigma parziale, non stack completo. Verifiche condizionate dalle assunzioni del modello.
	A17 – Interrogazione federata
	Apache DataFusion/Arrow, chDB, DuckDB/OpenIVM, Materialize.
	Accesso analitico a sorgenti eterogenee e viste senza duplicazioni non necessarie.
	Paradigma trasversale. Connettori, copie, latenza e fonte autorevole da qualificare.
	A18 – Sistema autoevolutivo
	HugAgentOS, Ultron, Hermes Agent; memoria, skill, harness, replay e gate.
	Apprendimento da traiettorie verificate, riuso di competenze e configurazioni.
	Separazione dei patrimoni informativi; non consentire modifiche autonome alle autorizzazioni, evidenze o release.
	

2. Architetture del CANTIERE


Architettura
	Infrastruttura candidata
	Meccanismo operativo
	Condizioni discriminanti
	C01 – CANTIERE cloud
	GitHub, Codex, Claude Code, Antigravity, GitHub Actions, Director.
	Incarichi persistenti, branch, revisioni, test e promozione controllata.
	Autonomia effettiva, blocco ambiente Codex, quote, segreti e indipendenza della revisione.
	C02 – Pipeline SOP
	Tencent LoopForge.
	Clarify, design, implement, review, test, sign-off; checkpoint MySQL; inner/outer RSI, replay e rilascio graduale secondo il rapporto.
	Docker socket e controllo host; self-hosted non significa egress nullo. Licenza/versione e ripresa effettiva da verificare.
	C03 – Supervisione processi
	OpenAI Symphony, Elixir/OTP.
	Dispatch di incarichi, processi supervisionati, ripresa e coordinamento coding.
	Costo di adattamento, persistenza e gate indipendenti.
	C04 – Autoevoluzione verificata
	HugAgentOS.
	Motori memoria, skill, orchestrazione; gate di attribuzione e ontologico; replay comparativo.
	Termini supplementari, Community Edition, accesso e attribuzione causale da verificare.
	C05 – Control plane multi-harness
	Mission Control, SuperQode; Agent OS come standard di specifica.
	Dispatch, revisione, spesa, sessioni e configurazioni di agenti differenti.
	Distinguere control plane, runtime e standard; evitare doppia orchestrazione.
	C06 – Harness estensibile
	DeepSeek Harness/Cordis, OpenCode, ACP, plugin e skill.
	Estensioni, sessioni, delega e sostituzione dei modelli.
	Developer preview, checkpoint effettivi, budget aggregati, autorizzazioni ed egress.
	C07 – Stack agentico integrato
	AgentScope, AgentTeams, ReMe, OpenJudge, DeerFlow.
	Collaborazione, memoria, valutazione e sandbox.
	Dipendenze, isolamento effettivo, riproducibilità e indipendenza del Judge.
	C08 – Intelligenza collettiva
	Ultron, Hermes Agent, HugAgentOS.
	Hub memoria/skill/harness, traiettorie verificate, blueprint, promozione e rollback.
	Separazione dei namespace, provenienza, nessun apprendimento silenzioso.
	C09 – Infrastruttura ibrida
	Runtime selezionato, SOP dichiarative, DICE/Dagger, GitHub Actions, simulazione e review indipendente.
	Composizione di strumenti esistenti in luogo di un Director proprietario monolitico.
	Riduzione netta dei servizi e del codice; nessun accoppiamento necessario con il prodotto professionale.
	

3. Repertorio tecnologico per responsabilità


Responsabilità
	Tecnologie e paradigmi
	Confronto e vincoli
	Autorità e specifiche
	Rust; Swift; Elixir/Ash; CUE, Nickel, KCL; Cedar/SymCC, OPA, OpenFGA, SpiceDB; Catala, Cangjie Magic, Pacta, BAML, AIR.
	Policy e contratti dichiarativi; separare validazione formale, correttezza giuridica ed effetti autorizzati. Ruolo indipendente dal modello; MITL inderogabile.
	Persistenza canonica
	SQLite/WAL, GRDB, Turso/Limbo; PostgreSQL, Absurd, pg_durable; XTDB/Datomic; grit-core; Object Prevalence/Prevayler, Pharo/Squeak/Lisp; Motoko, Acton, gerbil-persist.
	Fonte autorevole unica; archivio grezzo separato; transazioni, versioni, locator e bitemporalità. grit è bofeizhu/grit, non GritQL. Absurd e pg_durable non risolvono autonomamente un effetto esterno di esito incerto.
	Computazione e proiezioni
	Salsa, DICE, Skyframe, Buck2, Dagger, Nix; Ascent, Soufflé, egg/egglog, FlowLog, DBSP/Feldera, Noria, Doris IVM, OpenIVM/DuckDB, Materialize, SpacetimeDB, Convex, DataFusion, chDB, Strata, DolphinDB.
	Evitare più motori concorrenti di invalidazione; cache solo con dipendenze complete. DataFusion non accede automaticamente a ogni sorgente; verificare connettori. OCR e temperatura zero non garantiscono determinismo.
	Runtime durevole
	BEAM/OTP, Ash/Reactor/Oban/Jido; Restate, DBOS, Temporal, Flawless, Golem; Hail (akbashev/hail), Orleans, Dapr Actors, Akka, Proto.Actor.
	Supervisione, virtual actors, checkpoint, replay e ripresa. Hail è candidato Swift precoce; separare journal tecnico e stato canonico. Exactly-once esterno non presunto.
	Harness e strumenti agentici
	OpenFang; AgentOS/AIR; Osaurus, MicroClaw, Plasmite; DeepSeek Harness/Cordis; AgentScope, AgentTeams, DeerFlow, AgentRT, openJiuwen, openYuanrong, AIOS, QwenPaw, ZGI, Hermes Agent.
	Distinguere kernel, harness, runtime, control plane e standard; sostituibilità dei modelli. OpenFang upstream archiviato nella verifica precedente; discordanza di versioni da chiarire.
	Organizzazione e pianificazione
	Blackboard, Linda, GOAP, behavior trees, stigmergia, virtual actors, ECS (Bevy, Flecs, EnTT, Arch, Legion, WorldQL), LVars; Lingua Franca, MiniZinc/OR-Tools; Lustre/Zelus/SCADE.
	Organico permanente di specialisti e Case Director temporaneo. Precondizioni, effetti, budget, epoch, terminazione, escalation e concorrenza. ECS non sostituisce automaticamente database e policy.
	Memoria e retrieval
	CortexDB, CozoDB, grit, Graphiti/Zep, DocKG, TrustGraph, LightRAG, neurographrag, FTS5/sqlite-vec, SHACL/SPARQL; Hy-Memory/MemHub, ReMe, MemOS 2 Stardust, MemT, Ultron, Engram.
	Separare memoria dello Studio, pratica, agenti, metodologia e CANTIERE. Distinguere Engram di Gentleman-Programming, engram-agents, engram-ai.dev e vincents-ai. Memorie ausiliarie correggibili e decadibili; nessun decadimento delle evidenze canoniche.
	Routing cognitivo e contratti
	Ippon/Kettei, Reflex, AnyDecisionModel, piccoli modelli locali, AnyLanguageModel, AnyFoundationModels, BAML, DSPy, LMQL, Outlines, LLGuidance, XGrammar, HintPilot, SwiftAgent.
	Routing dinamico secondo compito, costo, qualità, confidenzialità e risorse. Contratti tipizzati non garantiscono verità. ToolExecutionDelegate e backend sostituibili da qualificare. Abbonamenti coding e PCC non presunti autorizzati per dati professionali.
	Trasporto e interoperabilità
	MCP, ACP, swift-acp, A2A/A2ABridge; Zenoh, NATS/JetStream, Iroh, Cyclone DDS; Loro, Automerge, LiveStore, Zero, Triplit, PowerSync, ElectricSQL, UCAN; primitive Apple.
	Zenoh pub/sub/query/storage; NATS broker e replay; Iroh QUIC/blobs/gossip; DDS QoS. Nessuno sostituisce ACID e riconciliazione semantica. Eliminare il bus se il Core basta. Continuità selettiva macOS/iOS.
	Isolamento e sicurezza
	WASM/Wasmtime/WasmEdge/Extism, WIT; XPC, App Sandbox, Apple Container, Virtualization.framework, Conch, Kruise Sandbox; Unikraft/HermitOS, capability OS, openEuler Agent Infra, SecretRef/ScopedEffect, AnonyMCP.
	Isolare tool, parser, segreti e dati; verificare egress, accesso host, revoca e privilegi. Unikernel e virtualizzazione da qualificare su Apple Silicon. Nessun dato reale nei test CANTIERE.
	Interfaccia professionale
	SwiftUI, App Intents, Spotlight, Handoff, WKWebView; Tauri, AshPhoenix/LiveView, Dioxus, Datastar, htmx, Slint, Floem; AG-UI, OpenUI, A2UI, Ant Design X, Astryx; tldraw/Make Real, React Flow, AntV G6/X6/Graphin, Glamorous Toolkit, Hazel/MPS, Typst.
	Frame navigabile e reciprocamente collegato a fatti, prove, documenti, argomenti, strategie, atti, annotazioni e incarichi. Viste dichiarative e canvas spiegabile. Nessuna UI Android richiesta; preservare integrazione con strumenti professionali.
	Documenti, revisione e connettori
	WordCraft bidirezionale, eSAW/PCT, Google Workspace, LawMCP, Osmantic ODS, Plannotator, OpenCodeReview, review.json, Chrome DevTools MCP; Collegio del dissenso; Archify, PPT Master, Google Workspace Skills.
	Revisione separata dalla redazione, ancore e provenienza, versioni e accettazione umana; nessun editor sostitutivo imposto. Conservare strumenti già adottati e controllo degli effetti professionali.
	Inferenza e percezione
	MLX, oMLX, Ollama, llama.cpp, Core AI, Foundation Models, Osaurus, Yunshu, FlagOS, Qwen/Ling; AnySpeechRecognizer, WhisperKit, FluidAudio, Moonshine, Parakeet, Qwen3-ASR; MinerU, Vision, dots.ocr, PaddleOCR-VL, HunyuanOCR, DeepSeek-OCR, ColQwen2.
	Mac Studio centrale; MacBook non nodi obbligatori. Prefill distribuito da misurare. Budget memoria unificata/KV cache, batch, concorrenza e QoS; nessuna quota GPU fissa presunta. Verificare qualità italiana, licenze e costi.
	Sviluppo e distribuzione
	GitHub, Codex, Antigravity, Claude Code, OpenCode, AtomCode, LoopForge, Symphony, Mission Control, Superpowers, Craft Anything, REA/Reverse Engineering Anything, SCIP, ast-grep, Agent TARS, Midscene, mise, GitHub Actions, Xcode Cloud, Sparkle.
	CANTIERE cloud separato. Toolchain riproducibile, fixture sintetiche, test Linux e Apple-specific, release firmate e promozione autorizzata. Firma non equivale a autorizzazione; rollback del codice non equivale a rollback dati.
	Qualificazione
	Cedar/SymCC, Quint, TLA+, Alloy, Stateright, reti di Petri colorate/CPN Tools; MadSim, Shuttle, Turmoil, Antithesis, TigerBeetle VOPR; cargo-mutants, replay, Scientist/diffy, OpenJudge, Apple Evaluations.
	Specifiche, protocolli, robustezza, regressioni e qualità cognitiva sono livelli complementari. Simulazione non sostituisce collaudo reale. Model checking verifica il modello e gli stati esplorati, non ogni comportamento del software.
	Evoluzione governata
	HugAgentOS, Ultron, LoopForge RSI, Darwin Gödel Machine, Hermes Agent, CEGIS, Souper, Rosette/Z3, SyGuS, Sketch, DSPy; Skill Factory e Frame architetturale autoriflessivo.
	Versionare skill, policy, procedure, ontologie e viste. Replay isolato, attribuzione, vincoli ontologici, regressioni, approvazione e rollback. Grammatica comune fra Frame professionale e architetturale, dati fisicamente separati.
	

4. Qualificazione comparativa
Vincoli inderogabili: requisiti R32, 35 aree, 14 ruoli, Case Director per pratica, integrità, riservatezza, MITL, autorità sugli effetti, separazione Archive/Frame/Workspace/Company Brain e CANTIERE. Topologia esclusivamente Apple: Mac Studio, due MacBook e due iPhone; nessun tablet. Valutare riduzione effettiva del codice, autonomia, semplicità, evoluzione, esperienza utente, efficienza, robustezza, sicurezza, indipendenza, costi e manutenzione. Nessuna graduatoria precostituita. Le proprietà riportate nelle ricerche non costituiscono risultati di collaudo.


Prova
	Oggetto
	Risultato da discriminare
	E1
	Durabilità e autorità
	Crash, ripresa, duplicazione, approvazione, esito esterno incerto; confronto journal SQLite, Postgres durable e runtime.
	E2
	Frame cognitivo
	Fascicolo sintetico con fonti, locator, conflitti, bitemporalità, invalidazione e ricerca; confronto grafo, relazionale, dataflow ed ECS.
	E3
	Agenti, routing e memoria
	Identità indipendente dal modello, handoff fra harness, memoria segregata, budget, contratti e qualità italiana.
	E4
	CANTIERE autonomo
	Incarico su repository sintetico, modifica, review indipendente, difetto deliberato, ripresa, regressione, rollback e promozione.
	E5
	Sicurezza e governo
	Policy, sandbox, prompt injection, accessi, egress, segreti e simulazione dei protocolli.
	E6
	Apple Silicon e UX
	Mac Studio, due MacBook e due iPhone; memoria, latenza, prefill, compilazione, ponte XPC, interazione e continuità offline selettiva.