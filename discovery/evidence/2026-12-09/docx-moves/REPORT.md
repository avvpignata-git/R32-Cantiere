# R33 · T16 · Prova differenziale DOCX: revisioni di spostamento

**Perimetro.** Cinque pacchetti OOXML sintetici, tre revisioni immutabili, due cicli di salvataggio per pacchetto. Il test esegue lettura, scrittura, rilettura e nuova scrittura. L'oracolo Python usa ZIP ed ElementTree, indipendenti dai parser Rust; separa corpo e caselle, valuta testo di destinazione, autore e data, marcatori e nomi dei movimenti, e controlla che i rami OOXML Choice e Fallback concordino sul testo e sulle revisioni. Non scambia le due rappresentazioni alternative di una casella per caselle distinte.

| Variante | Commit | Funzione nel confronto |
|---|---|---|
| Baseline WordCraft | [4d17547](https://github.com/storytold/craft-libs/tree/4d175476c6d1f5edc677553509cf88e5178de228) | Riferimento T16 |
| Genitore del fork | [e92bc8c](https://github.com/neilcawse/craft-libs/commit/e92bc8cbafedc037a54824acfa495bf5a3075a08) | Isola l'effetto specifico della patch dai cambiamenti già presenti |
| Fork | [ddcbd7b](https://github.com/neilcawse/craft-libs/commit/ddcbd7bbed5162b0023666c29d06c2b5d0d82a82) | Ripristina lo stato degli spostamenti per singola casella |

**Riproduzione.** Harness in `discovery/v2/qualification/docx-moves/`. Estrazione delle dipendenze di produzione dai pin; prima fetch dal registro pubblico, poi Cargo release con risoluzione bloccata e offline, ambiente senza segreti. Linux: spazio di rete indipendente tramite `unshare -Urn`. macOS: runner effimero standard, `sandbox-exec` con rete negata durante build e test. Nessun avvio di GUI, plugin, agenti o servizi. Nessuna modifica a main.

## Risultato Linux x86_64

| Fixture | Baseline WordCraft | Genitore | Fork |
|---|---|---|---|
| Spostamento nel corpo, senza marcatori di intervallo | Cancellazione + inserimento | Spostamento | Spostamento |
| Spostamento nella casella, senza marcatori di intervallo | Cancellazione + inserimento | Cancellazione + inserimento | **Spostamento** |
| Due spostamenti con testo identico, uno nel corpo e uno nella casella | Entrambi cancellazione + inserimento | Solo quello nel corpo resta spostamento | **Due spostamenti distinti**, con nomi e ID separati |
| Dal corpo alla casella, senza marcatori | Cancellazione + inserimento | Cancellazione + inserimento | Cancellazione + inserimento: **nessun collegamento inferito** |
| Dal corpo alla casella, esplicitamente marcato | Nome comune e tipo conservati | Nome comune e tipo conservati | Nome comune e tipo conservati: **nessun vantaggio specifico del fork** |

Esiti stabili al secondo salvataggio. In tutte le varianti e fixture rimangono il testo finale, il testo in revisione e i metadati di autore/data. Cambia la **semantica** delle revisioni, non il testo: degradare uno spostamento in due operazioni scollegate non equivale a conservarne la traccia. Trenta osservazioni XML controllate (3 pin × 5 fixture × 2 salvataggi). I nomi espliciti tra storie sono deliberatamente condivisi mentre gli intervalli si chiudono nella rispettiva storia.

**Prestazioni (microprova, non benchmark Word).** Mediana [min–max], per lettura + salvataggio + rilettura: baseline 2,35 [1,89–2,43] ms; genitore 2,03 [1,89–2,32] ms; fork 2,14 [1,85–2,32] ms. Cinque lotti di 500 operazioni per variante, su fixture minime in memoria. Fasce sovrapposte: la prova non dimostra né un rallentamento stabile né un guadagno.

**Licenze e dipendenze.** Nessuna modifica a manifest, lock o testi MIT/Apache/NOTICE fra genitore e fork. Il lock ridotto e l'inventario dichiarato delle licenze coincidono per i tre pin. Conservare attribuzioni e NOTICE del pin selezionato, oltre alle licenze delle dipendenze (incluso Unicode-3.0 ove congiunto). Il controllo è documentale e sui manifest della chiusura compilata; non estende le licenze a font, asset o applicazioni fuori perimetro.

**Proposta reversibile.** Qualificare `ddcbd7b` come candidato al port mirato per gli spostamenti interni alle caselle, non come acquisizione del fork. La correzione non si applica direttamente alla baseline T16: il genitore conteneva già la ricostruzione delle coppie di spostamento nel corpo. Prima di qualunque integrazione, isolare quel prerequisito e portare solo il delta minimo, mantenendo queste fixture come prova di regressione. Non inferire spostamenti tra storie a partire dal solo testo coincidente. Nessuna verifica di resa grafica, di interoperabilità con Microsoft Word o di comportamento su documenti reali; la fixture trasversale esplicita attesta il round-trip XML, non il supporto di Word.

Traccia documentale dei prerequisiti (non compilati singolarmente): [a32ce64](https://github.com/neilcawse/craft-libs/commit/a32ce64e29e5f5f3748ceef7644f4c0c9b28ad7c) introduce il riconoscimento delle coppie senza intervalli; [493ba73](https://github.com/neilcawse/craft-libs/commit/493ba730b8cc73e1699340e709c8e13bf61fccb6) richiede testo identificabile; [e92bc8c](https://github.com/neilcawse/craft-libs/commit/e92bc8cbafedc037a54824acfa495bf5a3075a08) estende l'isolamento a intestazioni, piè di pagina, note e commenti. Il confronto eseguibile prova il genitore nel suo insieme, non la sufficienza di ciascun commit.

## Replica macOS ARM64

La [replica nativa su macOS 15.8.2 ARM64](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48239625297) è riuscita: tre build e tre prove Rust, verificate su tutte le stesse 30 osservazioni di fixture e passaggio. L'oracolo OOXML è identico byte per byte a Linux x86_64 (SHA-256 `599f728523088cb97c483799b0f6d8432bd5f8be4422870db4295d13235176bd`). L'identità riguarda l'osservazione dell'XML, non i byte del file DOCX completo. Il [runner GitHub standard su repository pubblico](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job) non ha richiesto spese.

Sullo stesso runner, mediana [min–max] per lettura + salvataggio + rilettura: baseline 1,91 [1,58–2,15] ms; genitore 2,24 [1,76–2,49] ms; fork 2,78 [2,51–3,43] ms. Il fork risulta circa il 24% più lento del genitore in questo singolo ordine di esecuzione su macOS. È un segnale da ricontrollare con run intercalati, perché ogni variante è stata misurata in sequenza su un solo runner. Non usarlo come stima di produzione o motivo per assumere un port già qualificato sotto il profilo prestazionale.
