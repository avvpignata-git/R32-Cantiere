# R33 – Architettura candidata | 14 dicembre 2026

Stato: proposta per collaudo, non decisione definitiva. Specifiche e repertorio dei donatori: R33_CONTEXT_MASTER.md. Stato delle prove: R33_CURRENT_STATE.md. I vincoli amministrativi e professionali restano vigenti.

## 1. Principi e confini
Qualità professionale inderogabile; coordinamento deterministico; cognizione ibrida; abbonamenti valorizzati; indipendenza dei runtime. Un solo coordinatore operativo, nessuna duplicazione dei sette motori. Separare identità, modello, runtime, metodo e stato. Antigravity primo candidato operativo, non scelta esclusiva. Nessun sistema amministrativo autorizzazioni né storico indiscriminato delle decisioni; conservare contributi e dissensi agentici professionalmente utili. Frame differito, nessuna memoria concorrente.

### Sei livelli funzionali e tre cicli di lavoro

La configurazione ibrida D riduce il software che lo Studio deve mantenere. La scelta di un prodotto per un livello non comporta l’adozione delle sue altre funzioni. Un prodotto può coprire più livelli se resta possibile sostituirlo senza perdere il lavoro.

| Livello | Responsabilità di R33 | Componenti da confrontare |
|---|---|---|
| 1. Infrastruttura | Accesso dalle due postazioni, disponibilità a scrivania chiusa, ripresa e sincronizzazione | Workspace, Drive e nodo dello Studio. Deposito locale e inferenza hanno dimensionamenti indipendenti |
| 2. Company Brain | Identità, metodo e competenze trasferibili | OKF, ICM, Infinite Brain OS e Harness, Maestro e Agent Skills |
| 3. Autonomia operativa | Ricevere eventi, distinguerne le conseguenze e riattivare gli incarichi | Funzioni native, Hermes, Durare, Restate e Temporal |
| 4. Organico cognitivo | Affidare il lavoro, assistere l’esecutore e conservare l’indipendenza del contraddittorio | Antigravity, Hermes ed esecutori intercambiabili |
| 5. Ambiente professionale | Portare l’avvocato dalla pendenza al punto preciso della fonte e alla proposta di modifica | Rune, Hermes Desktop, ArtCraft e viste adattive |
| 6. Evoluzione permanente | Riprodurre gli errori, provare le correzioni e verificarne la trasferibilità | Skill Factory, R33 Lab e PCR-LAB |

Questi livelli indicano chi svolge una funzione. Le sette responsabilità logiche del sistema descrivono invece i contratti da rispettare anche se più funzioni sono affidate allo stesso programma. I livelli di pertinenza L1–L7 del contesto restano distinti da entrambi.

Nel **ciclo operativo** un evento apre o aggiorna un incarico. Nel **ciclo cognitivo** l’esecutore e gli assistenti trasformano le informazioni pertinenti in un elaborato o in una questione da sottoporre all’avvocato. Nel **ciclo evolutivo** un errore riproducibile diventa una prova di laboratorio. I primi due cicli condividono pratica, incarico, revisione e fonti. Al terzo passa una riproduzione sintetica del problema. Solo una modifica qualificata e approvata può rientrare in esercizio.

### Prototipazione integrata

La priorità è produrre un elaborato sintetico che un secondo avvocato possa riprendere da un’altra postazione, con un diverso esecutore. La ricerca di altri componenti parte da un impedimento emerso nel ciclo, dalla possibilità di sostituire codice da sviluppare o da un risultato verificabile da migliorare. Per ogni candidato si indica quale passaggio semplifica e si ripete la prova senza di esso. Le funzioni restano definite anche quando cambia il software incaricato di svolgerle.

### Configurazione di riferimento

La configurazione preferenziale è l’ibrida D nella sua forma minima. R33 conserva le identità, il metodo, i riferimenti alle prove, lo stato portabile e i controlli forensi. La prima prova affida ad Antigravity la formazione del gruppo quando l’incarico lo richiede. Per le attività semplici basta la delega diretta. Il coordinatore deterministico può ridursi alle verifiche e alla ripresa che l’ambiente scelto non garantisce. Non si presume necessario sviluppare un orchestratore autonomo. Le due postazioni condividono su Drive i documenti e le risorse professionali. Sul nodo dello Studio risiedono lo stato dell’incarico e i riferimenti necessari per riprenderlo. Un solo coordinatore governa il passo corrente. Si parte dalla delega diretta a un esecutore qualificato e si usa Durare con SQLite come termine di confronto per la ripresa locale. La scelta del coordinatore resta aperta.

Il punto di continuità fra due esecutori è il lavoro in corso. Per ogni elaborato si deve poter rispondere a quattro domande. Qual è la versione sulla quale posso intervenire? Quali istruzioni restano vincolanti? Quali prove sorreggono o contraddicono il passo in esame? Quale operazione potrebbe essere già stata eseguita? Le prime tre risposte consentono di ricostruire il lavoro professionale. La quarta impedisce che una ripresa produca due volte lo stesso effetto.

| Esigenza | Soluzione da provare per prima | Che cosa può essere eliminato o sostituito |
|---|---|---|
| Continuità della pratica | Stato esterno e tre assistenti concorrenti con l’esecutore | Il Case Assistant presidia le conoscenze, lo Skill Assistant le competenze e il Compliance Sentinel i vincoli. Un ulteriore gestore unitario resta un termine di confronto sperimentale. |
| Orientamento fra le risorse | Una mappa ICM per fase e rinvii alle risorse approvate | Si può evitare la trasmissione integrale del catalogo. Restano obbligatori l’inventario delle fonti e la verifica dei passi decisivi. |
| Strumenti | Un catalogo L0 comune, con una selezione per incarico realizzata dall’adattatore | Se il canale offre già questa distinzione, bastano la traduzione dei comandi e la prova di conformità. Nessun servizio IronClaw dedicato. |
| Ripresa | Confronto tra ripresa nativa e Durare con SQLite, a parità di stato esportabile | Se il canale nativo regge anche al cambio di esecutore, si può omettere il motore aggiuntivo. Restate può prendere il posto della ripresa locale se risolve una lacuna misurata nella gestione concorrente. |
| Ricerca | Accesso diretto e indice lessicale ricostruibile | Un indice relazionale si giustifica per nessi omessi, una memoria temporale per successioni o rettifiche mal ricostruite. Occorre isolare i due errori prima di scegliere GBrain o Hindsight. |
| Esecuzione e collaudo | Canali ufficiali e riproduzione locale di risposte sintetiche | Rig rimane in laboratorio finché un adattatore esistente copre l’incarico. ZeroClaw offre un criterio per distinguere il nuovo tentativo dal cambio di esecutore. Si esclude il cambio automatico dopo un rifiuto definitivo. |

La possibilità più utile per lo Studio è far proseguire una revisione a un altro avvocato mentre il primo verifica una prova sopravvenuta. I due lavorano sulla stessa base identificata. La proposta del secondo resta separata se la base cambia. Il Case Assistant individua i passaggi che dipendono dalla nuova prova, compresi quelli approvati da segnalare all’avvocato. Lo Skill Assistant riapre la scelta del metodo solo se cambia l’operazione. La prova decisiva consiste nel conservare le parti estranee alla rettifica e nel ritrovare anche l’obiezione rimasta senza risposta. Il Compliance Sentinel segnala se il nuovo elemento richiede di rimettere all’avvocato una parte già approvata. Il sopravvenire della fonte non estende da sé il perimetro della correzione.

La scelta della scrivania resta indipendente da quella dell’esecutore. Si confrontano la prima estensione Rune A e la composizione D con Hermes e ArtCraft sul medesimo incarico. Antigravity conserva la priorità per la prova dell’organico. Una libreria utilizzabile senza interfaccia può essere acquisita anche se la relativa applicazione è scartata.

### Unità di lavoro

L’unità da preservare è l’elaborazione professionale attraverso tutte le sue revisioni. Il criterio decisivo è che il secondo avvocato, il giorno seguente e con un altro esecutore, possa intervenire sul medesimo testo, conoscendo ciò che resta da decidere e ritrovando le prove, senza ricostruire la conversazione.

### Divisione del lavoro cognitivo

Ogni richiesta scritta o dettata arriva nella sua formulazione originale, in parallelo, allo specialista incaricato e ai tre assistenti. L’esecutore professionale è al centro dell’elaborazione. Può essere il redattore, il ricercatore, il revisore, un altro specialista o lo stesso Case Director quando svolge un incarico proprio. Nessun assistente riscrive il mandato per conto dell’avvocato, decide la tesi o filtra in via esclusiva l’accesso alle fonti.

| Funzione | Patrimonio e continuità | Contributo alla singola operazione |
|---|---|---|
| Case Assistant | Fascicolo, agenda, comunicazioni, accordi, memoria della pratica e futuro Frame. Una continuità distinta per ciascuna pratica | Prepara documenti, ricerche, sentenze e passi esatti. Richiama decisioni ancora rilevanti e segnala anche spontaneamente fatti trascurati o incompatibili |
| Esecutore professionale | Identità e competenza dello specialista incaricato. Durata legata all’incarico | Interpreta la richiesta, governa il ragionamento, chiede integrazioni, verifica gli elementi decisivi e produce l’elaborato |
| Skill Assistant | Company Brain trasversale allo Studio, con selezioni separate per incarico | Anticipa e porge la skill, lo strumento, il precedente redazionale o la procedura pertinente nella versione adatta all’esecutore |
| Compliance Sentinel | Istruzioni vigenti dell’avvocato, regole approvate e limiti del singolo incarico | Richiama il vincolo pertinente, indica il passaggio a rischio e propone una verifica mirata. |

La prima implementazione da sperimentare crea tre istanze dello stesso agente generalista, con identità, skill e contesti di lavoro distinti. Possono condividere modello, software e harness. L’esecutore riceve la richiesta originale nello stesso momento e può cominciare subito. Se una risorsa tarda, attendono solo le operazioni che ne dipendono. Un modello condiviso può accodare le inferenze. Il collaudo dovrà distinguere disponibilità simultanea della richiesta, avvio dei lavori e sovrapposizione effettiva delle elaborazioni.

La sala operatoria descrive il rapporto fra esecutore e assistenza informativa e strumentale. Il medico di base conosce la storia del paziente, il chirurgo esegue l’intervento, la strumentista segue l’operazione e prepara quanto occorre al passo successivo. Lo Skill Assistant non interrompe il ragionamento per illustrare il catalogo o prescrivere una strategia.

Per lavori complessi il Case Director temporaneo dirige gli specialisti e risponde dell’unità della pratica. Il coordinatore tecnico esegue e riprende i passi. La distribuzione della richiesta è diretta, senza un passaggio sistematico attraverso il Case Director. Le approvazioni spettano all’avvocato. Una lettura autonoma dello specialista non è una nuova richiesta dell’avvocato.

### Infrastruttura proposta

Due MacBook indipendenti dal finanziamento, Drive per originali, documenti correnti e patrimonio metodologico, esecutori prevalentemente cloud. Un nodo dello Studio, separato dalle postazioni, mantiene lo stato operativo, esegue i connettori e ospita gli indici necessari. Il mini-PC N100 da 32 GB è un banco di prova. Per dimensionarlo contano memoria di picco, tempi di ripresa e carico concorrente dei due avvocati, senza dimensionarlo per modelli locali.

Prima ipotesi Debian minimale con systemd e, per i soli servizi che lo richiedono, Compose. Preferire NixOS se la ricostruzione verificata su un nodo pulito e il ritorno alla versione precedente riducono la manutenzione complessiva. Confrontare anche le alternative M10–M13. Il ripristino della macchina e il recupero dei dati sono prove diverse. Conservare una copia indipendente di fonti, testi, competenze e stato corrente. Ripristinare una pratica a campione senza accesso al deposito primario e verificare testi approvati e riferimenti. Nessun NAS o acceleratore quale prerequisito.

### Decisioni infrastrutturali indipendenti

| Decisione | Punto di partenza | Quando cambiare |
|---|---|---|
| Postazioni e mobilità | Due MacBook, accesso mobile e continuità del lavoro su Drive | Dimensionare l’interfaccia nativa sulla base dei limiti documentati delle applicazioni disponibili |
| Servizi permanenti | Nodo separato con stato operativo, connettori e indici ricostruibili | Sostituire il sistema operativo se aggiornamento, recupero o manutenzione lo giustificano. Confrontare anche le alternative applicative di M10–M13 |
| Deposito e copie | Drive con ripristino indipendente | Introdurre un deposito locale se capacità, indisponibilità o requisiti di recupero lo richiedono. Non vincolare questo passaggio all’inferenza |
| Calcolo | Modelli cloud qualificati per ruolo | Confrontare Apple Silicon, NVIDIA, AMD Ryzen AI Max e sistemi a memoria condivisa dopo aver misurato i carichi trasferibili. Nessun marchio imposto al nodo di inferenza |

Accettare la configurazione iniziale soltanto se il lavoro può essere ripreso da una postazione diversa, anche in assenza di NAS e di acceleratore. Il recupero del server si verifica senza copiare la cache privata del modello.

## 2. Componenti e contratti

### Un incarico, tre viste dello stesso lavoro

L’avvocato vede gli elaborati disponibili, le attività pendenti e le domande che richiedono il suo intervento. Gli specialisti vedono la bacheca della lavorazione corrente nei limiti del ruolo e della fase. Il coordinatore vede dipendenze, tempi ed esiti. Tutte le viste si ricostruiscono dallo stesso incarico. Chiudere una notifica modifica soltanto la sua presentazione.

Una produzione sopravvenuta illustra il funzionamento. Il Case Assistant individua le questioni incise dalla fonte. Lo Skill Assistant predispone gli strumenti di confronto. Il Compliance Sentinel richiama le parti già approvate e il perimetro della rettifica. L’analista e il redattore possono lavorare in parallelo su copie logiche della stessa revisione. I due verificatori esaminano autonomamente gli originali prima di vedere le rispettive conclusioni e la tesi suggerita. La bacheca riunisce poi gli esiti senza cancellare i contrasti. All’avvocato arriva il passo interessato con i rinvii alle due prove e la questione ancora aperta.

Il coordinamento tecnico attende eventi senza interpellare modelli. Una notifica duplicata non avvia un secondo incarico. Un esito tardivo resta separato finché non se ne verifica la base. La conclusione tecnica attiva, quando necessaria, la valutazione professionale del risultato. Il Case Director conserva la responsabilità dell’unità del lavoro complesso.

### Dall’evento alle conseguenze professionali

Il nodo riceve una PEC anche a scrivania chiusa. Distingue la ricezione del messaggio dal contenuto dell’allegato e identifica la pratica prima di esporre materiale agli specialisti. Se l’attribuzione è dubbia, presenta il dubbio in una sola pendenza. Conserva l’originale e separa una ritrasmissione dalla produzione di un documento diverso.

La disposizione operativa, o Disposition, collega l’osservazione alle conseguenze pertinenti. Una produzione può aggiornare il quadro informativo, richiedere un confronto documentale, aprire un incarico specialistico e far emergere una questione per l’avvocato. Il coordinatore risveglia soltanto le attività interessate. Le Professional Factories eseguono le procedure applicabili attraverso i comandi comuni. Una preparazione autonoma non autorizza invii, depositi, modifiche del testo approvato o conferme di scadenze.

L’attesa dei termini, la rilevazione del completamento e la deduplicazione sono deterministiche. Lo specialista valuta se una prova modifica la strategia. La continuità del servizio si misura chiudendo la scrivania, interrompendo il nodo e ripresentando lo stesso evento. La seconda postazione deve ritrovare una sola pendenza e lo stesso passo dell’originale.

### Procedure professionali condivise

Le Professional Factories sono famiglie di procedure del Company Brain. Ogni procedura combina dati identificati, competenze, incarichi, strumenti, controlli e un risultato riscontrabile.

| Procedura | Lavorazione e controllo | Esito |
|---|---|---|
| Acquisizione documentale | Identificare originale e revisione, estrarre, controllare impronta e posizione | Fonte reperibile e questioni collegate |
| Ricerca giuridica | Delimitare il quesito, reperire anche precedenti contrari, verificare gli originali | Risposta motivata con limiti e rinvii |
| Redazione | Applicare metodo e istruzioni alla revisione autorizzata, confrontare le parti protette | Proposta circoscritta sull’elaborato |
| Revisione e contraddittorio | Formare i pareri indipendenti, confrontare le obiezioni e riaprire i soli punti incisi | Testo verificato e dissensi ancora rilevanti |
| PEC | Correlare originale e ricevute, verificare esiti e ambiguità | Stato documentato, eventuale intervento dell’avvocato prima dell’invio |
| Skill Factory | Riprodurre un errore in laboratorio, confrontare varianti con casi separati | Competenza candidata da sottoporre ad approvazione |

Le procedure si combinano senza applicazioni separate. I riferimenti collegano questioni e fonti nei due sensi. La ricerca offre dapprima i soli riferimenti quando è selettiva e consegna direttamente il lotto completo quando il controllo riguarda tutti gli elementi. Le attività differibili aggiornano viste derivate soltanto se la base è ancora valida.

| Responsabilità | Candidati | Residuo R33 |
|---|---|---|
| Agent | Antigravity SDK, Strands, Gembassy | identità canoniche, qualificazione |
| Task | Orkestra, Strands, LangGraph, Dynamic Workflows | unico kernel, stato durevole ed effetti esterni |
| Context | Case Assistant e Skill Assistant, ICM, strumenti nativi, OpenViking, MCPMate | lettura per revisione, estrazione, controllo delle dipendenze e composizione selettiva |
| Memory | sessioni native, CodMate, Hermes, Claude Mem | handoff cognitivo e stato operativo |
| Workspace | Workspace MCP, ArtCraft, MCP Apps | raccordi forensi |
| Model Router | ACP, CLI, PyModel, Decisions | ammissibilità, qualità, costo e quota |
| Policy | Compliance Sentinel, istruzioni, hook, verifiche deterministiche | metodo PCR, protezione testo, controllo professionale |

Contratto proposto executor: start/resume/status/cancel, risultati tipizzati, riferimenti artefatti, modello effettivo, modalità economica, errori quota, checkpoint; separare sessione nativa e handoff neutro. Contratto task: incarico, pratica, specialista, dipendenze, risorse obbligatorie, criteri di uscita, risultato, stato, tentativi e identificativo idempotente per effetti esterni. Nessun LLM necessario per transizioni ordinarie. Planner cognitivo su richiesta; non nuovo ruolo permanente. Case Director dirige professionalmente la pratica e gli atti; nessun Act Director.

Il coordinatore associa i quattro contributi alla stessa richiesta, alla pratica pertinente e alla revisione di base. La trasmissione simultanea riguarda l’input, senza duplicare il fascicolo nelle quattro viste di lavoro. Prima di applicare un contributo tardivo, verificare che la revisione e lo scopo siano ancora attuali. Un assistente privo di integrazioni utili può limitarsi a confermare la disponibilità delle risorse predisposte. Se manca un elemento decisivo, l’esecutore lo recupera direttamente o esplicita il limite prima di concludere sul punto.

### Prima di ripetere una scrittura

Il coordinatore associa l’operazione al destinatario, alla revisione attesa e all’impronta del contenuto. Se si interrompe dopo la richiesta, l’esecutore subentrante verifica l’esito presso il destinatario. Una corrispondenza univoca consente di chiudere il passo. Un contenuto diverso o più corrispondenze impongono di isolare il conflitto. Se il riscontro è indisponibile o ancora incompleto, l’operazione resta sospesa e il lavoro indipendente prosegue. Una risposta vuota di un indice in ritardo non dimostra l’assenza dell’effetto.

Un nuovo tentativo è ammissibile soltanto quando il destinatario garantisce la deduplicazione della stessa operazione oppure quando è accertato che il primo tentativo non ha prodotto né potrà produrre effetti. Restano fermi i controlli professionali. Il coordinatore respinge il risultato tardivo di chi ha perso la titolarità del passo. Questo controllo locale da solo non impedisce una scrittura tardiva presso il destinatario.

## 3. Alternative da collaudare

| Configurazione | Composizione | Prova che ne decide l’utilità |
|---|---|---|
| A · Minima | Workspace, tre assistenti ed esecutore distinti su canali ufficiali, skill esterne, stato essenziale sul nodo | Riprendere un atto fuori dalla sessione Google con le parti approvate intatte. Se basta, fermarsi qui. |
| B · Modulare | Un motore durevole, adattatori separati, indice specializzato ed eventuale memoria derivata | Misurare se ripresa per passo e recupero aggiuntivo compensano gestione e dipendenze. |
| C · Integrata | Una piattaforma copre agenti, sessioni e strumenti. R33 conserva le fonti e il contratto di uscita | Esportare e proseguire senza la piattaforma. Se il passaggio dipende da uno stato privato non esportabile, limitare l’uso al singolo servizio. |
| D · Ibrida preferenziale | Workspace e harness esistenti, richiesta originale in parallelo ai quattro destinatari, risorse ICM, stato corrente esterno, primitive documentali selettive | Inserire un solo componente ulteriore per volta, a fronte di una lacuna riprodotta in A. Togliere il componente se non migliora la prova. |

La preferenza per D riguarda il disegno. A stabilisce quanto poco sia necessario installare. La continuità documentale e il controllo del perimetro di modifica devono funzionare già nella configurazione minima.

### Confronto delle alternative a parità di incarico

Antigravity Orchestrator separa la pianificazione dall’esecuzione. Swarm è candidato a sostituire distribuzione del lavoro e bacheca quando la condivisione è compatibile con l’indipendenza dei giudizi. Se la visibilità è indiscriminata, tenere i verificatori fuori dal gruppo fino alla consegna del primo parere. La separazione dei modelli non garantisce quella dei ruoli.

First Mate offre un’alternativa per distribuire incarichi mediante convenzioni ed eventi. Hermes è il confronto per l’intera scrivania, Desktop Inbox per la sola coda delle pendenze. Deep Agents compete come ambiente di esecuzione sostitutivo. Paperclip si giustifica solo se l’assegnazione concorrente resta insufficiente. Restate deve dimostrare un vantaggio nella ripresa. Questi prodotti non formano un elenco di servizi da installare insieme.

### Possibili implementazioni del coordinatore

Le quattro varianti K riguardano il solo coordinatore. Ciascuna è valutabile dentro più configurazioni.

K-0. Delega diretta con stato esterno e controllo deterministico del passo. Misura il valore aggiunto delle quattro varianti seguenti.

K-A. SDK Antigravity dominante, Dynamic Workflows, delega ACP/MCP/CLI.

K-B. Strands AI Functions dominante, Coordinator/Thread e adattatori, SDK Google ove utile.

K-C. kernel Orkestra estratto da dominio coding, SQLite e runtime delegati.

K-D. LangGraph con checkpoint e runtime delegati.
Non sovrapporre quattro coordinatori. Confrontare ciascuno con fixture identica; preferire soluzione minima che superi requisiti inderogabili. Rust per primitive documentali e componenti che lo giustifichino, non obbligo universale; Python per SDK/workflow/lab, TS per bridge, SwiftUI eventuale, MD/YAML canonici.

### Combinazioni che rendono confrontabili le proposte dei consulenti

**Minima.** Lo specialista usa i canali ufficiali disponibili. I tre assistenti leggono gli stessi riferimenti professionali attraverso ICM e Agent Skills. La ricerca diretta, un piccolo risolutore di pratica e i controlli documentali costituiscono il termine di confronto. L’assenza di un runtime ulteriore non esonera dal recupero dopo interruzione.

**Modulare.** Provare singolarmente l’oggetto durevole per elaborato, il riproduttore degli effetti, il servizio di assegnazione e la memoria temporale. Restate, Rig, Paperclip e Hindsight rispondono a quattro domande diverse. Non installarli in blocco per poi attribuire al singolo prodotto il risultato complessivo.

**Integrata.** Verificare che un ambiente agentico o una piattaforma per il nodo permetta accesso programmatico ai risultati, isolamento della singola pratica, esportazione e recupero dei riferimenti originali. Se un vantaggio è disponibile solo nell’interfaccia del fornitore, può essere utile all’avvocato ma non è una primitiva acquisita dagli assistenti.

**Ibrida.** La prima estensione da confrontare, se la ricerca di base omette nessi decisivi, è una proiezione ricostruibile delle relazioni e delle fonti. Inserire GBrain se migliora il reperimento, Hindsight se serve il recupero temporale e Letta se la manutenzione attiva supera i meccanismi di sessione. Adottare solo la parte necessaria. Se lo stesso risultato è raggiunto con una ricerca deterministica e il pacchetto di lavoro, il servizio più complesso resta in riserva.

Il confronto fra i coordinatori K-A–K-D è distinto. L’opzione Antigravity SDK con Strands AI Functions va verificata assegnando a uno solo dei due il controllo del passo corrente. Confrontare anche la delega diretta a un esecutore senza SDK aggiuntivo. Se il secondo coordinatore è eliminabile senza perdita di ripresa o qualità, eliminarlo.

## 4. Organico e Brain
Sedici identità permanenti, il Case Assistant, lo Skill Assistant, il Compliance Sentinel e i tredici ruoli professionali: Chief of Staff, Secretary, Evidence Analyst, Legal Researcher, Legal Strategist, Act Writer, Act Reviewer, Defence Reviewer, Devil’s Advocate, Source Validator, Style Editor, Document Formatter, Document Controller; Case Director temporaneo. Definizioni indipendenti da modello e runtime, risorse comuni e specifiche. Gembassy dimostra modello condiviso e ruoli sequenziali, non qualità legale; PASS solo consultazioni facoltative. Maestro candidato generatore multi-runtime; adattatore SDK da provare.
Constitution, Agent Library, Skill Library, Procedure Library, Decision Library, Knowledge Library, Template Library, Evaluation Library, Skill Factory, Runtime Adapters. Recuperare PCR approvate integralmente, preferenze Pignata/Cau distinte. Manifest, schema, dipendenze acicliche, risorse obbligatorie, progressive discovery, test. Hydrogen/Neon prima destinazione Google, poi altri. Learn, Hermes, Gembassy per proposte; LegalQuants e L-MARS per metodo; GEPA/Meta-Harness/RRSI per ottimizzazione; PCR-LAB holdout indipendente, approvazione prima della promozione.

La costituzione del Brain precede la scelta dell’harness. Il patrimonio comprende identità e Constitution, prescrizioni, definizioni degli agenti, competenze e procedure, conoscenze professionali, modelli ed esempi approvati, catalogo delle capacità, verificatori ed evidenze. Lo Studio cura ciascuna risorsa in un solo luogo. Gli adattatori per le diverse destinazioni si rigenerano da quella fonte. Ogni perdita di una prescrizione o di una dipendenza rende inidoneo l’adattatore.

Drive presenta cartelle comprensibili agli avvocati. ICM espone la mappa e le istruzioni della fase. OKF è candidato per le sole conoscenze derivate. Infinite Brain OS può fornire schemi e verificatori, Infinite Brain Harness il raccordo fra depositi e Maestro la generazione delle rappresentazioni. Se due strumenti producono lo stesso risultato si conserva quello che richiede meno manutenzione a parità di fedeltà. I documenti originali rimangono nel loro formato. Un Notebook può raccogliere materiali per una competenza. La Skill Factory propone una skill portabile, la confronta con esempi positivi e negativi e la sottopone ad approvazione. Una correzione locale resta circoscritta al suo incarico.

## 5. Contesto e memoria

### Dalla conoscenza comune alla singola operazione

Le regole comuni, la competenza del ruolo e la materia orientano lo Skill Assistant. Pratica, questione, fonti ed evidenze orientano il Case Assistant. L’incarico corrente vincola tutti e tre gli assistenti e l’esecutore. L’ordine di consultazione dipende dall’esigenza del momento. Una nuova prova può cambiare l’interpretazione della vicenda, senza per ciò stesso modificare le regole professionali.

Esempio di applicazione. Alla richiesta di replicare a una produzione sopravvenuta, il Case Assistant identifica versione, data, dichiarazioni incompatibili e richieste già formulate. Lo Skill Assistant predispone il metodo di confronto, la competenza processuale e le istruzioni redazionali. Il redattore consulta gli originali, determina il significato della produzione e sviluppa la replica. Il revisore antagonista riceve le medesime fonti e strumenti di confutazione, senza ereditare come premessa la tesi del redattore.

Quando cambia soltanto la modalità di consegna, una nuova skill di impaginazione può bastare. Quando cambia una fonte, vanno riesaminati i passi e le conclusioni dipendenti. Quando cambia il modello, vanno trasferiti stato e riferimenti, controllando la diversa compatibilità degli strumenti. Nessuno di questi eventi richiede di ricostruire automaticamente l’intera pratica.

### Prescrizioni e disponibilità degli assistenti

Il Sentinel recupera sempre le direttive vigenti applicabili alla lavorazione, anche se la conversazione è stata compattata. Prima del lavoro individua l’ambito, durante la stesura segnala le deviazioni e prima della consegna verifica quelle rimaste. Una parte protetta resta tale finché l’avvocato non modifica espressamente la relativa istruzione. Il controllo della fonte e il contraddittorio conservano autonomia.

Si prova anzitutto lo stesso modello intermedio in tre istanze distinte. L’infrastruttura comune consegna la richiesta originale, distingue le revisioni e scarta gli apporti scaduti. Non occorre un quarto agente di coordinamento. Si aumenta la capacità del solo ruolo che mostra un’insufficienza su casi indipendenti. La disponibilità permanente si ottiene riattivando le istanze quando serve. Il dimensionamento considera sovrapposizione effettiva, picchi e tempo inattivo.

### Il ciclo della revisione

1. L’esecutore riceve la richiesta originale insieme ai tre assistenti, con il riferimento alla pratica, alla sezione attiva e alla revisione corrente, ove disponibili. Se il destinatario di una correzione è ambiguo, sospende la sola modifica dubbia.
2. Il Case Assistant confronta la richiesta con lo stato in vigore, individua le fonti e verifica quali indicazioni restano efficaci. Un chiarimento può non mutare nulla. Una rettifica modifica le sole istruzioni o dipendenze interessate. L’istruzione testuale dell’avvocato resta disponibile integralmente.
3. Contemporaneamente lo Skill Assistant predispone le risorse metodologiche e il Compliance Sentinel individua le istruzioni da rispettare nella revisione. I tre assistenti distinguono ciò che serve ora sulla scrivania da ciò che rimane pronto, reperibile nel fascicolo o consultabile in biblioteca. Se cambiano materia, esecutore o fonti, rivalutano soltanto le risorse interessate. Le porzioni stabili sono riutilizzabili finché valide. La nuova sessione si apre solo quando serve.
4. L’esecutore può interpellare separatamente ciascun assistente oppure aprire direttamente la fonte. Se una richiesta ripetuta non produce nuovi elementi, segnala la lacuna. Source Validator e Devil’s Advocate partono dall’inventario completo e formano il primo giudizio senza ricevere la conclusione suggerita.
5. Il nucleo confronta la base di lavoro con la revisione corrente, verifica il perimetro della modifica e protegge le parti approvate. In presenza di una nuova versione concorrente conserva la proposta separatamente e non sovrascrive il testo. Un controllo letterale positivo lascia aperto il giudizio sulla portata della prova.

**Esempio.** L’avvocato chiede di sostituire una data nel terzo paragrafo e lasciare intatte le conclusioni. L’esecutore riceve il paragrafo, la richiesta e il documento pertinente. Se scopre che la stessa data nelle conclusioni è incompatibile, segnala il conflitto e lascia intatte le conclusioni. Alla ripresa, il nuovo esecutore ritrova il punto aperto senza riproporre la modifica non autorizzata.

### Stato portabile e limiti della delega

| Oggetto | Fonte autorevole | Che cosa trasferire |
|---|---|---|
| Elaborato | Documento corrente su Drive | ID, revisione, sezioni, testo esatto recuperabile e impronte delle parti approvate |
| Incarico | Stato corrente sul nodo | Obiettivo, istruzioni letterali vigenti, ambito modificabile, questioni aperte, esclusioni ancora efficaci e prossimo passo |
| Prova | Originale identificato e verificato | Riferimenti, estratti, natura probatoria, fonti contrarie e dipendenze |
| Metodo | Company Brain dello Studio | Identità, competenze e procedure applicabili con versione |
| Riserva informativa | Case Assistant, con rinvii alle fonti della sola pratica | ID, revisione, locator, pertinenza e contraddizioni aperte |
| Riserva strumentale | Skill Assistant, con rinvii al Company Brain | Competenze predisposte, versioni e compatibilità per ruolo, fase e modello |
| Vincoli applicabili | Istruzioni originali e regole del Company Brain | Testo letterale, ambito, riferimenti alle parti protette e rilievi da verificare sulla revisione corrente |
| Sessione | Esecutore | Solo informazioni necessarie per riprendere, senza presumere trasferibili cache o ragionamenti interni |

Il Working Context Package è una vista ricostruibile di questi oggetti. Se un riferimento non è risolvibile, la lacuna è esplicita. Un testo recuperato da un indice obsoleto non può sostituire l’originale. Dopo una rettifica, invalidare solo i risultati dipendenti e riesaminare anche le inferenze collegate.

I tre assistenti ripartono dallo stato esterno. Le loro conversazioni sono sostituibili. Il Case Assistant ricostruisce anche perché un’opzione è stata esclusa, quando serve a evitare di riproporla. Lo Skill Assistant distingue una correzione della pratica da un criterio generale proponibile alla Skill Factory. Nessuna promozione senza approvazione. Il nucleo determina quali byte sono stati letti, se la revisione è attuale, se un passo coincide e se una modifica oltrepassa il perimetro. Il Context Engine può quindi ridursi a primitive condivise. Il grado di riduzione dell’intero harness dipende soprattutto da ripresa affidabile, portabilità e integrità documentale.

### Quando serve un servizio di memoria

Provare prima lettura diretta, mappa ICM, censimento delle risorse e relazioni esplicite. Se manca un legame fra prove, confrontare Cognee e GBrain. Se manca l’ordine temporale, confrontare Hindsight. Se si confondono interlocutori o preferenze, valutare Honcho. Per la manutenzione nelle pause confrontare Letta con una transazione condizionata alla revisione. Il servizio che supera la prova deve consentire la ricostruzione delle viste dopo la sua rimozione.

### Metodi e donatori da confrontare
ICM RinDig contratti di fase, gerarchia di pertinenza R33 distinta da profondità OpenViking L0/L1/L2. Selezione deterministica obbligatori, grafo dipendenze, lessicale/semantica, rerank, decision models, scoperta autonoma e sufficiency gate. Catalogo MCP trasversale e proiezioni per ruolo; confrontare lazy tools SDK con MCPMate. No omissioni per budget. Separare memoria conversazionale nativa, osservazioni derivate, checkpoint cognitivo (questioni, acquisizioni ancorate, ipotesi, dissenso, prossimi passi), stato operativo durevole, patrimonio professionale futuro Frame. Originali autorevoli. CodMate, Hermes, Claude Mem e OpenViking donatori selettivi, non archivi concorrenti.

## 6. Cognizione e contraddittorio
LOCAL/SUB_DPA/API_DPA/SUB_CONSUMER; qualificare specifico servizio, dati e condizioni, poi capacità professionale, infine costo e quota. SDK cloud API, locale senza cloud; CLI/ACP ufficiali per abbonamenti, no proxy inferenziale né riuso OAuth. Gateway a consumo. API infrastrutturali 10–20 EUR/USD mensili ordine accettabile, 100 da valutare; non autorizzazione di spesa. Misurare consumi separati e non duplicare materiali nel planner. Inferenza locale eventuale, da confrontare su Apple Silicon, NVIDIA, AMD e altre architetture idonee. Mac Studio 64 GB, LiteRT/MLX/oMLX/llama.cpp fra le ipotesi; modello condiviso fra identità. Decision Tool decide/assess/score, quesiti dinamici dagli LLM, incertezza/astensione, verifica originale; mai probabilità di vittoria. L-MAD indipendenza iniziale, confronto mirato, fonti, dissenso; L-MARS esistenza, identificazione, fedeltà, pertinenza, supporto, applicabilità. No consenso forzato.

## 7. Strumenti e scrivania

### Scelta della superficie di lavoro

La prova più informativa consiste nell’aprire una produzione sopravvenuta dall’elenco delle pendenze, mettere a confronto due passi identici di diversa provenienza, annotare quello corretto e riprendere la bozza con un altro esecutore. Lo Studio deve poter cambiare la scrivania senza perdere questa relazione. Al centro della vista occorre il documento. A lato devono restare disponibili l’incarico, gli elementi contrari e le modifiche proposte.

| Variante della scrivania | Che cosa si riusa | Sviluppo residuo e criterio di scelta |
|---|---|---|
| Rune A, personalizzazione dell’applicazione | Schede, conversazioni, progetti, pannelli, notifiche, ricerca e anteprima | Prima prova attraverso estensioni, senza mantenere una copia divergente dell’applicazione. Costruire il pannello delle pendenze, la corrispondenza pratica e progetto, il risolutore dei passi e il collegamento agli esecutori. Scartare questa strada se le funzioni essenziali restano subordinate a un server OpenCode o richiedono modifiche invasive a ogni aggiornamento |
| Rune B, applicazione R33 sul motore | Disegno, comandi, finestre, schede e controlli selezionati | Massimo controllo sulla disposizione professionale. Restano da costruire navigazione, ripresa, gestione delle finestre, adattatori, distribuzione e accessibilità. session-view trascina il modello di trascrizione OpenCode. Giustificata se A impedisce un flusso essenziale e le alternative esterne non lo coprono |
| Rune C, sole librerie senza interfaccia | Ricerca nel testo estratto, controllo di schede e protocollo Office | Acquisizione concreta di laboratorio. Può servire Hermes, MCP Apps o un’interfaccia nativa. Restano il disegno completo della vista scelta e il collegamento fra risultati, originale e revisione. Mantenere solo le primitive che superano il confronto con le soluzioni disponibili |
| D, composizione selettiva | Hermes per residenza e comunicazione, Rune per la superficie documentale, ArtCraft per le operazioni, viste adattive se utili | Collegare eventi e comandi a un unico incarico. Scartare la composizione se introduce due code da riconciliare manualmente, memorie concorrenti o un costo complessivo superiore senza vantaggio professionale |

Le varianti A, B, C e D della scrivania sono indipendenti dalle configurazioni generali del §3. La variante A misura ciò che basta estendere. La D deve dimostrare quali passaggi elimina rispetto ad A e a Hermes usato da solo. Si valuta C libreria per libreria. La costruzione di B si giustifica solo per una lacuna professionale residua.

**Confronto con Hermes.** La [vista pubblicata di OpenCode Rune](https://github.com/anomalyco/opencode-rune/blob/2f3114d433a17e55a5221431f8d2b3cc1d746713/docs/assets/app-hero-light.png) affianca conversazione, navigazione e confronto delle modifiche. È una buona base per lavorare su due testi, ma file Git e numeri di riga devono lasciare spazio a documenti, note, pagine e revisioni. [Desktop Inbox](https://github.com/Nj07r/hermes-desktop-inbox/tree/6f15596861030a71215c1bb02306c960b11402a3) è più vicina all’esigenza di distinguere una richiesta di intervento da un semplice aggiornamento. Conservare una sola coda di lavoro, costruita dallo stato R33. Antigravity è il riferimento per la delega, MCP Apps per una vista circoscritta dentro un ambiente esistente, CodMate per componenti Apple. SwiftUI resta l’alternativa se accessibilità, dettatura o continuità fra dispositivi risultano insufficienti.

**Viste adattive.** Confrontare una vista fissa con la stessa operazione resa mediante A2UI, eventi AG-UI o un’applicazione MCP. Una cronologia, una tavola delle allegazioni e una revisione affiancata devono risolvere sullo stesso originale ogni rinvio. La vista può essere ricostruita e non contiene l’unica copia di una correzione. Il Frame rimane differito. Le modifiche concorrenti tramite Yjs restano sperimentali finché la ricomposizione non preserva note, revisioni, formattazione e riferimenti ArtCraft.

**Economia della ricerca.** Usare gli intervalli restituiti dal motore come indizi di posizione. Prima di mostrare una citazione controllare nel documento originale versione, estremi e testo circostante. Per un riscontro letterale su testo già disponibile confrontare prima la scansione diretta. La ricerca normalizzata serve anche a trovare grafie diverse. Un estratto tagliato o una lista accorpata per sessione non bastano per concludere che la prova sia completa.

**Misurazione comparativa.** Sulle due postazioni ripetere a parità di dati apertura a freddo e a caldo, ricerca con accenti, confronto di revisioni, navigazione a una nota, dettatura con correzione, cambio di modello e ripresa dopo arresto. Per ogni superficie registrare esiti corretti, interventi manuali, errori di posizione, leggibilità, navigazione da tastiera e VoiceOver, tempi mediani e al 95° percentile, memoria fisica complessiva con processi secondari, energia e costo del successivo aggiornamento. Una citazione attribuita alla pagina sbagliata esclude la configurazione. Il confronto visivo e quello dei manifest non consentono una graduatoria prestazionale.

Lo Skill Assistant consulta il catalogo comune. L’adattatore espone all’esecutore gli strumenti effettivamente utilizzabili per quella fase, distinguendo esplicitamente nessuno strumento, un insieme nominato e un profilo risolto. Nella verifica di una citazione il revisore può consultare gli originali della pratica senza ricevere alcun comando di modifica. Se cambia esecutore, si ricostruisce la selezione sul nuovo canale prima di usarlo. Un’anteprima troncata serve alla ricerca. Per citare occorrono il passo risolto sull’originale, la sua posizione e il contesto sufficiente a escludere omissioni di senso.

Workspace MCP ufficiali dove sufficienti, ArtCraft/WordCraft e craft-libs per documenti, locator e PEC; PCT/eSAW, firma, FatturaPA, agenda, Tasks, Drive, mobilità Apple. Confronto fra Rune, Hermes e MCP Apps prima di dimensionare SwiftUI; CodMate donatore viste/sessioni, non intera applicazione. Frame futuro indipendente via MCP, formato non deciso, Archive originale distinto. Nessun tablet, nessun obbligo offline permanente.

## 8. Qualificazione e acquisizione

### Matrice di scelta per funzione

Il repertorio tecnico del Master conserva i riferimenti puntuali ai file, alle revisioni e alle licenze già esaminate. Le righe seguenti individuano ciò che vale la pena acquisire e la condizione per farlo. Un candidato senza revisione, licenza e prova pertinente resta in valutazione. Le stime di impegno sono relative alla configurazione minima.

| Funzione | Candidati e parte utile | Scelta proposta, costo e discriminante |
|---|---|---|
| Nodo | Debian, NixOS, sistemi dichiarativi e piattaforme M10–M13 | Debian come termine di confronto. Investire nella dichiaratività se riduce il lavoro di ripristino. Nessuna dipendenza da hardware dedicato. |
| Ambiente di lavoro | Drive, Docs, Notebook, Gemini, Agent, Minis, Studio | Acquisire le funzioni native qualificate. Misurare i passaggi manuali e la possibilità di esportare senza perdere le fonti. |
| Accesso | Antigravity, Gemini CLI, Codex, Claude Code, OpenCode, OpenCodeGo | Adattatori sottili per canale. Separare abbonamento, API e condizioni. Un connettore funzionante non prova la copertura della quota. |
| Interoperabilità | MCP e RMCP, ACP, A2A | Distinguere accesso a strumenti, controllo di sessioni e delega fra agenti. Nessun protocollo ulteriore se basta un canale ufficiale. |
| Durata | Ripresa nativa, SQLite con Durare, Restate, Temporal, Obelisk e alternative M14 | Conservare il minimo che riprende correttamente il passo. Un server ulteriore ha costo permanente. Decisivo l’arresto fra effetto remoto e registrazione. |
| Runtime | Rig, Strands, Orkestra, LangGraph, SDK Google, ZeroClaw, IronClaw | Estrarre solo adattatori, invocazione strumenti e gestione di sessione mancanti. Evitare un secondo ciclo di orchestrazione. |
| Coordinamento | Paperclip, BuckyOS, OpenDAN, GigaOS, AgentsOS, ChittiOS e altri candidati M14–M19 | Valutare risveglio, delega e sospensione. Evitare una struttura gestionale parallela. Se manca codice riutilizzabile, resta il principio. |
| Autonomia | FreeHand, harness adattivi, esecutori nativi | Delegare all’esecutore la strategia di ricerca. Conservare il controllo delle revisioni fuori dalla sua memoria modificabile. |
| Metodo | OKF, ICM, Infinite Brain OS, Agent Skills, Maestro, Uliya | Acquisire convenzioni, indici e verifiche strutturali selettive. Un’unica definizione approvata per più destinazioni. |
| Ricerca | Drive, FTS5, GBrain, OpenViking | Partire da ricerca diretta e confronto lessicale. Giustificare ogni indice aggiuntivo con recuperi utili e tempi di rigenerazione. |
| Memoria | Graphiti, Hindsight, Letta/MemGPT, Hermes, CodMate, Claude Mem | Confrontare recupero temporale e gestione dei blocchi. Scartare l’uso probatorio di una ricostruzione priva di riscontro. Misurare anche scrittura e consolidamento. |
| Integrità | ArtCraft, WordCraft, PdfCraft, craft-libs, strumenti nativi | Privilegiare locator, estrazione e confronto circoscritto. Qualificare separatamente motori documentali, verifica PEC ed effetti esterni. |
| Revisione | Source Validator, Devil’s Advocate, L-MARS, L-MAD, Legal Performance Lab | Conservare accesso autonomo, verifica della pertinenza e dissenso. Nessuna media assorbe una regressione critica. |
| Cooperazione | Swarm, Blackboard, First Mate, Paperclip | Usare la delega più semplice che conservi contributi autonomi e ripresa |
| Scrivania | OpenCode Rune, Hermes, Desktop Inbox, ArtCraft, A2UI, AG-UI, MCP Apps | Misurare il passaggio da pendenza a fonte e da elaborato a ripresa su altro dispositivo prima di commissionare SwiftUI |
| Interfacce agentiche | AXI e TOON su MCP, gh-axi | Confrontare il trasferimento complessivo fino alla risposta verificata |
| Memoria derivata | Infinite Brain Harness, Honcho, Cognee | Una sola mappa delle risorse. Aggiungere solo ciò che recupera evidenze altrimenti perdute |
| Esecuzione | Deep Agents e ambienti nativi | Un solo ciclo di esecuzione per incarico, con esportazione dello stato |
| Miglioramento | Harness², SIM, GEPA, SkillOpt, SkillsBench, Meta-Harness, RRSI, LangSmith Engine | R33 Lab riproduce gli errori, PCR-LAB verifica i casi indipendenti. In esercizio restano le regole approvate |
| Web | Context.dev, Firecrawl, Playwright, Chrome DevTools AXI | Confrontare estrazione e interazione sul costo per fonte completa e verificabile |

### Un solo laboratorio evolutivo

Prima della prova la Skill Factory descrive il difetto, la modifica candidata e il criterio che potrebbe smentirla, secondo il metodo Wager. SIM conserva l’esperienza tecnica riusabile. Harness² riguarda l’ambiente di esecuzione, GEPA le istruzioni, SkillOpt la singola competenza. Si cambia un elemento per volta. Con il metodo di confronto di SkillsBench si misura anche quanto ottenga lo stesso esecutore senza la competenza.

Il Verdict di PCR-LAB distingue l’effetto sul difetto originario, i risultati su casi riservati, gli effetti su altri incarichi e la trasferibilità. Una regressione critica impedisce la promozione. L’esperimento non modifica le prescrizioni professionali né valuta le decisioni discrezionali dell’avvocato.

### Sviluppo residuo e modello economico

La scelta progettuale confermata riguarda la separazione fra metodo, contesto, esecuzione e prova. La disponibilità di codice per un’intera piattaforma non equivale alla disponibilità di un modulo indipendente. Sono candidati all’estrazione singola gli adattatori di sessione, i lettori di documenti, i controlli strutturali e i meccanismi di ripresa indicati nel repertorio. Prima dell’incorporazione occorrono dipendenze chiuse, licenza verificata sul componente, prova isolata e confronto con la funzione nativa.

Stima preliminare per un prototipo sintetico D con due esecutori accessibili e un formato documentale. Sono giornate tecniche di lavoro, ipotesi di pianificazione interne, non preventivo o impegno del fornitore.

| Lavoro residuo | Giornate | Principale variabile |
|---|---:|---|
| Risoluzione pratica, stato corrente e pacchetto portabile | 3–5 | Stabilità di ID e revisioni |
| Distribuzione parallela, dialogo con gli assistenti e due adattatori | 3–6 | Ripresa ufficiale o ricostruzione esterna |
| Protezione di sezioni, riscontri e conflitti | 4–8 | Qualità degli identificativi strutturali |
| Ripresa, verifica indipendente ed esportazione | 3–6 | Effetti ambigui e disponibilità degli strumenti |
| Totale indicativo | 13–25 | Esclusi esercizio, tempi di attesa, campagne lunghe, integrazioni PEC/PCT, UI nativa e Frame |

La forchetta riguarda il prototipo di base e non quantifica ancora l’integrazione del terzo assistente. Misurare separatamente il costo marginale di istanziarlo, alimentarlo e verificarne i rilievi. Non comprende la personalizzazione di OpenCode Rune, una nuova applicazione Rune, l’adozione integrale di Hermes, la gestione di servizi di memoria o una piattaforma di ottimizzazione. Se la delega nativa è sufficiente, riesaminare anzitutto le 3–6 giornate per distribuzione e adattatori, mantenendo la verifica di portabilità e indipendenza. Nessun risparmio è ancora dimostrato. Ogni funzione già qualificata riduce il corrispondente lavoro. Se occorre costruire un editor, un runtime o una via di accesso non disponibile, la stima decade e va rivalutata l’alternativa. Non dedurre ore residue del fornitore o conformità al finanziamento da questa forchetta.

Nel quadro B26 del Master, da verificare sugli originali, le due postazioni valgono complessivamente 2.987,28 euro. Escludendo dal solo confronto tecnico l’acceleratore di 3.311,87 euro rimangono 4.732,29 euro di hardware inclusi monitor e UPS. Nessuna variazione al preventivo. Il riuso del nodo disponibile comporta zero acquisti per la prova. Per NAS e acceleratore l’esborso iniziale proposto è zero. Restano da dimensionare backup, energia e manutenzione.

Il riferimento B26 per Workspace equivale a 50,45 euro mensili complessivi su 24 mesi. È un importo progettuale, non un prezzo corrente. Il costo mensile effettivo comprende canoni attivi senza duplicare gli inclusi, copie indipendenti, energia, manutenzione e consumi espressamente autorizzati. Per il nodo sempre attivo ogni watt medio aggiunge circa 0,73 kWh al mese. Per ciascun incarico separare quota assorbita, marginale fatturato e canoni allocati. Non sommare due volte token già inclusi nell’ingresso. Contare scrittura e lettura della cache secondo il canale, output, correzioni, controlli, riprese e consumi di ciascun assistente, inclusa la preparazione non utilizzata. Le simulazioni M57 non sono aggregabili.

### G0 e programma di decisione

Per ogni combinazione di servizio, piano, modello e canale accertare in successione accesso ufficiale, titolo contrattuale, DPA e trattamento applicabile, identificazione del modello, incarico sintetico, quota osservata, addebito, ripresa ed esportazione. Se manca una misura, indicarla come ignota. Una prova su account personale con dati sintetici non abilita l’uso professionale. Nessuna spesa implicita.

Il prototipo M61 verifica l’intero tragitto da una richiesta naturale a una ripresa con altro esecutore. M62 verifica che un organico mantenga ruoli distinti e accesso indipendente. M63 misura la continuità a 100, 200 e 500 iterazioni sullo stesso elaborato. M64 isola l’apporto di ciascun donatore. Il confronto breve A–F sulla selezione delle fonti non sostituisce le serie lunghe. Il Context Manager unitario e le varianti con assistenza assente o parziale sono controlli sperimentali. Gli incarichi non possono perdere un’istruzione vincolante o modificare una parte approvata al cambio di fornitore. A qualità equivalente decidono lavoro manuale residuo, costo, quota, latenza e manutenzione.

### Qualificazione distinta dei quattro profili

Selezionare per ruolo sulla medesima pratica. Per il Case Assistant prevalgono ricostruzione documentale e temporale, fedeltà dei passi e capacità di anticipare omissioni. Per lo Skill Assistant contano pertinenza della scelta, compatibilità, tempestività e assenza di istruzioni superflue. Per il Compliance Sentinel misurare violazioni rilevate, omissioni, falsi allarmi e tempestività rispetto alla modifica interessata. Per l’esecutore contano qualità del ragionamento, tenuta dell’argomentazione e fedeltà alle istruzioni. Partire da modelli frontier di riferimento e verificare separatamente se un modello più leggero possa sostenere la funzione strumentale senza regressioni. Nessuna scelta automatica per costo. I quattro ruoli possono impiegare lo stesso modello con sessioni separate.

Misurare anche il tempo effettivo fino alla risposta utilizzabile, distinguendolo dalla somma dei tempi dei quattro attori che lavorano in parallelo. Confrontare, a parità di compito e di stato portabile, assistenza unitaria, sola assistenza informativa, sola assistenza strumentale, coppia informativa e strumentale e configurazione completa con il Compliance Sentinel. Verificare che un cambio dell’esecutore lasci intatta la memoria della pratica e comporti la sola rivalutazione degli strumenti dipendenti dal destinatario.

Restano al committente la promozione di regole generali, l’uso di dati professionali su un nuovo canale, gli acquisti, le spese ricorrenti ulteriori e le eventuali modifiche del perimetro finanziato. Nessun nuovo acquisto è necessario per decidere fra le prime ipotesi.

### Criteri di scelta economica e professionale

Gli scenari di M57 pongono tre ipotesi distinte. La stabilità del prefisso può ridurre le riletture. La manutenzione periodica può preservare la continuità con finestre più brevi. Una ricomposizione costosa a ogni turno può invece cancellare il vantaggio della cache. Nella configurazione a quattro ruoli registrare separatamente preparazione documentale, scelta delle competenze, verifica dei vincoli, ragionamento professionale, revisione e interventi correttivi. Contare il lavoro di recupero svolto dall’avvocato, comprese le occasioni in cui è costretto a ripetere una correzione.

Valutare prima l’integrità di testo e istruzioni, la reperibilità delle fonti contrarie e la possibilità di ripresa. Escludere la variante che corregge una data nell’atto e ne altera una seconda fuori dall’incarico, anche se dimezza consumi o latenza. A qualità equivalente scegliere la configurazione che richiede meno lavoro professionale ripetitivo e meno manutenzione. Distinguere ore di sviluppo, attività redazionale per le skill e gestione continuativa del nodo.

Per G0, la configurazione più economica è quella che consente l’intero incarico con le condizioni richieste. Se il canale sostenibile consente solo uso interattivo, registrare il limite senza presumere che sia utilizzabile da un processo autonomo. La selezione fra abbonamento, consumo autorizzato e calcolo locale dipende dalle operazioni effettivamente trasferibili, non dal prezzo nominale per token.

### Qualificazione tecnica

H01–H15 come §11 del Context Master. Fake executor, fault injection, lease/fencing/idempotenza effetti, ripresa, quota, cambio runtime; test qualità giuridica, fonti, integrità, riservatezza non compensabili. REA/Craft Anything: estrazione isolata per file/commit/licenza, compilazione, test differenziali, costi residui. Priorità operative nel Current State. AGPL/GPL da qualificare, non importare indiscriminatamente. Non main/merge, nessuna spesa autonoma, dati sintetici/pubblici, impegno Matteini ≤ R30 e deroghe secondo vincoli amministrativi. 

## 9. Esclusioni architetturali e motivazioni
Non sviluppare sette motori autonomi né imporre Rust universalmente: duplicazione e costi. Non adottare Antigravity esclusivo o più coordinatori concorrenti: dipendenza e complessità. Non adottare demo Hybrid Orchestrator/Gembassy come kernel durevole: limiti di persistenza, strumenti e verifica. Non adottare cache CodMate come archivio autorevole: ricostruibile e fallibile. Non imporre memorie concorrenti, log amministrativo o gestione autorizzazioni generalizzata: estranei alle esigenze e fonte di incoerenza. Non introdurre Act Director: responsabilità del Case Director. Non sviluppare UI SwiftUI completa o Frame come prerequisiti: collaudare prima le superfici esistenti, Frame differito. Non escludere API per principio né imporre dismissione Google: convenienza e sostituibilità sono criteri, non vincoli assoluti. Non usare fallback qualitativamente inferiore, proxy inferenziale o OAuth estratto: qualità e condizioni contrattuali. Per l'elenco completo e le esclusioni di singoli donatori, fare riferimento al §14 del Context Master.
