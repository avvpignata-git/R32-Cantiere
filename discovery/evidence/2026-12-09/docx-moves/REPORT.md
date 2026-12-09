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

**Replica macOS ARM64:** [esecuzione GitHub Actions](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48239625297); stato al deposito Linux: ancora in esecuzione.
