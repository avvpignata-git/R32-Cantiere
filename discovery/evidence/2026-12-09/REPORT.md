# R33 · T16 · Qualificazione ArtCraft (lotto 1)

**Esito:** pacchetto v2 eseguito; quattro librerie compilate su Linux x86_64 in release, con **68 prove superate (64 upstream, quattro differenziali), una ignorata, zero fallite**. Cinque prove Python superate. [Workflow cloud](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48224796409) superato per smoke test e ricognizione pubblica minima. Nessun merge e nessuna spesa autorizzata o sostenuta. Non è stato collaudato macOS/ARM64.

## Proposte per il nucleo R33

| Priorità | Modulo e fonte immutabile | Esito e confine |
|---:|---|---|
| 1 | [craft-atomic, 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/atomic) · [origine 8df3d87](https://github.com/storytold/craft-libs/commit/8df3d87d8b9d2ff1a714f89e01bf5b75d3ee0bd6) | **ACQUIRE candidato**, solo sostituzione singolo file. Prova di scrittura abortita preserva il contenuto precedente; confronto con scrittura/sync/rename. 50 sostituzioni 4 KiB: 84,57 ms complessivi, un campione. Non prova crash di macchina, concorrenza distribuita, ACL o macOS. |
| 2 | [craft-sniff, 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/sniff) · [origine 0700051](https://github.com/storytold/craft-libs/commit/070005125f0af1a5ae4a59002270e5849505bfc0) | **ACQUIRE candidato** per indicare il formato, non per convalidarlo. Zero dipendenze. Confronto sintetico PDF/PNG/testo/vuoto: circa 57–59 ns/chiamata contro 1,4–1,6 ns per oracolo ridotto a due firme, non equivalenti per copertura. Anche un file troncato con solo prefisso PDF viene etichettato PDF. |
| 3 | [craft-jsonc, 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/jsonc) | **ACQUIRE candidato** per modifica puntuale di configurazioni commentate. Fixture: parità semantica con serde_json in strict, preservazione byte fuori edit, rifiuto dei commenti in strict e del superamento limite. 0,94–0,95 µs contro 0,35–0,37 µs per parsing puro serde_json, non usabile come confronto di editor completi. Escluso dal contratto autoritativo del Frame. |
| 4 | [Craft Anything evidence, 214a549](https://github.com/storytold/craft-anything/tree/214a5491f50eb2a5af3cb026bff88ed71fb0d979/crates/evidence) | **PORT sperimentale, CANTIERE-only**. Unicode fuori BMP e hash verificati con un oracolo indipendente; risultato alterato cambia ID, summary e indicatore di contenuto non lo cambiano. 3,42–3,49 µs per ID sul fixture. Non assumere JCS completo, firma, o integrità del flag. L'adattatore T16 conserva ID e provenienza separati e mette tutti i dati in stato non attendibile. |

**Non acquisiti:** nessun codice upstream è stato copiato nel ramo pubblico. Il ramo contiene harness, adattatore e prove originali T16, più manifest di evidenza. Queste sono proposte, non decisioni di architettura. Il repository non contiene `r33d`: nessun test di integrazione end-to-end con quel processo è rivendicato.

## Licenze e candidati in attesa

- [craft-libs LICENSE-MIT](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/LICENSE-MIT), [NOTICE](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/NOTICE) e [Craft Anything NOTICE](https://github.com/storytold/craft-anything/blob/214a5491f50eb2a5af3cb026bff88ed71fb0d979/NOTICE): il codice selezionato dichiara MIT OR Apache-2.0; marchi e asset non sono automaticamente coperti. Le chiusure Linux sono quelle nei lockfile ridotti, con versioni, fonti e checksum confrontati con i lockfile upstream. Rilevato anche Unicode-3.0 con unicode-ident. Le dipendenze non scaricate fuori target non sono dichiarate qualificate. Preparare NOTICE e attribuzioni della chiusura esatta prima di distribuire.
- [craft-docx, 4d17547](https://github.com/storytold/craft-libs/tree/4d175476c6d1f5edc677553509cf88e5178de228/crates/docx) è il punto di partenza, non l'intera WordCraft. [craft-pdf, 9888a585](https://github.com/storytold/craft-libs/commit/9888a585) da provare solo con feature di lettura. [craft-mime, 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/mime) da provare con EML e allegati sintetici; S/MIME richiede qualifica separata. [MailCraft](https://github.com/UCSLabs/mailcraft) è una derivazione comunitaria, non storytold/mailcraft.
- **REJECT dal nucleo:** [artcraft-services LICENSE.md](https://github.com/storytold/artcraft-services/blob/8b007cb029c575bf1b1cc4500a57ec738d914633/LICENSE.md) reca termini fair-source restrittivi, distinti dal dual licensing di craft-libs. [ArtCraft desktop NOTICE](https://github.com/storytold/artcraft/blob/435fd573582df9957177639816cb4e276538c134/NOTICE) non concede diritti su determinati asset. Non importare interi alberi di app.
- **REA solo CANTIERE:** [morluto/rea 3c32c85](https://github.com/morluto/rea/commit/3c32c85c816da6833be62abdc0978d4b04b92879), licenza MIT. Provato il contratto di importazione JSON locale su fixture R33, non MCP aperto né integrazione di strumenti esterni. Le dichiarazioni del risultato non diventano autorizzazioni e non si valuta alcun software di terzi.

## Riproduzione e perimetro

Installato Rust/Cargo 1.100.1 da componenti ufficiali e verificati SHA-256 (vedere TSV). Sorgenti estratti via Git agli SHA immutabili; Cargo ha risolto e scaricato le sole dipendenze del target, separatamente dalla build. Compilazione e test `cargo test --locked --offline --release --workspace --lib --tests -- --nocapture` in nuovi namespace user/network con ambiente azzerato, senza credenziali. Il tentativo di usare Bubblewrap è stato rifiutato dal runner sulla configurazione di loopback; il fallback non rivendica un nuovo isolamento del filesystem. Benchmark esplorativi, tre ripetizioni correlate salvo atomic; non equivalgono a una misura di latenza di prodotto.

Il censimento API ha restituito **94 repository pubblici storytold (89 non archiviati)**. Il catalogo ufficiale e i candidati comunitari sono fonti distinte. I fork non fanno parte di una scansione globale esaustiva: conservare paginazione seletta, errori e SHA per distinguere una mancata copertura da un risultato negativo. Nessun commit di fork viene promosso senza diff, build e fixture dedicati.

## Integrazioni sperimentali e aggiornamento del lotto

La prova live REA ha impiegato il pacchetto di registro `rea-agents@7.0.0`
(`sha512-aIQx6EVG94lYF0B6CR9LZY0Su+rfhekljIgEdCrAvB/YwIeL9heJYgDDXvKn/2XIbuggNLAs512JmWmAodGMng==`),
distinto dal commit di riferimento documentale. Installazione senza script né dipendenze opzionali.
`inspect-artifact` ha analizzato una ZIP sintetica con un solo file di testo, offline, senza provider
esterni. Il primo import reale ha evidenziato `analysis_profile: null` nel risultato portabile:
corretto il contratto e aggiunta una regressione, per un totale di **6 prove Python**. L'ispezione
`complete-within-substeps` non equivale a copertura integrale; non sono stati eseguiti i passi suggeriti dal dato.
La fixture Rust di Craft Anything ha prodotto un record Evidence reale, importato separatamente dal
record REA. Le proiezioni JSON nel ramo conservano impronte e ID, non percorsi locali. Nessun servizio
MCP, credenziale, esecuzione remota o modello richiesto.

**craft-mime + craft-codepage**, stessa revisione `32764922248316a8888aa68721cda80c368d505b`:
compilazione isolata feature di default; **una ulteriore prova differenziale superata** (totale Rust
**69**). Etichetta e byte dell'allegato coincidono con `email.parser.BytesParser` su un messaggio
sintetico; il limite di input imposto segnala troncamento. Tre batch da 20.000 parsing: circa
2,17–2,25 µs/chiamata in questo ambiente. **EXTRACT candidato** dopo audit mirato dei limiti e
chiusura delle licenze; questo non verifica autenticità, certificati o S/MIME.

Censimento combinato: 94 repository dell'organizzazione principale e 12 della comunità candidata.
Lettura diretta delle refs: 104 URL hanno restituito il commit del branch dichiarato, 2 repository
di asset non hanno restituito una ref verificabile. Le licenze dell'inventario sono metadati GitHub,
non autorizzazioni, e gli asset non entrano nella proposta. Il fork ArtCraft Venice BYOK conferma
la divergenza storica (20 commit avanti/61 indietro al primo confronto); è escluso dal nucleo perché
introduce un fornitore esterno, non una primitiva Rust locale.

## Esiti aggiuntivi: documenti e fork

- **[craft-docx, 4d17547](https://github.com/storytold/craft-libs/tree/4d175476c6d1f5edc677553509cf88e5178de228/crates/docx) · EXTRACT candidato.** Compilata la chiusura runtime di nove crate senza GUI, con prove OOXML sintetiche. L'oracolo indipendente XML distingue testo inserito/soppresso; il parser lo conserva, e i due testi restano distinti dopo riscrittura e rilettura. Rifiutato input non ZIP. Tre micro-batch da 1.000 letture: circa 59–178 µs/lettura, maggiore variabilità e nessun confronto di velocità con Word. Non vale come prova di impaginazione, commenti, caselle di testo o round-trip integrale di documenti Office.
- **[craft-pdf, 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/pdf) · EXTRACT candidato, feature `read` soltanto.** Su un PDF sintetico il conteggio pagina coincide con Poppler `pdfinfo`; il limite di input imposto e il solo prefisso `%PDF-` sono rifiutati. Circa 9–17 µs/apertura su un solo PDF minimale. La [provenienza Hayro vendorizzato](https://github.com/storytold/craft-libs/blob/32764922248316a8888aa68721cda80c368d505b/vendor/hayro-syntax/SOURCE.json) distingue il codice PdfCraft dal riferimento di compatibilità Hayro; conservare MIT/Apache e attribuzioni. Non qualificati rendering, firme, OCR, font, scrittura o decodifica immagini.
- **Conto consolidato:** 71 prove Rust superate, 1 ignorata, 0 fallite; 6 Python. Le sette unità proposte sono primitive o fette verificabili, non l'adozione automatica delle rispettive app. Misure sintetiche senza pretesa di SLO. Le chiusure scaricate e quelle soltanto risolte nel lockfile sono distinte nel TSV.
- **[CI ricognizione fork](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48225376350):** quota anonima esaurita sul primo passaggio, risolta con token effimero GitHub di sola lettura. 13 upstream, 2.600 occorrenze di fork nelle prime due pagine (non deduplicate fra upstream), 32 coppie confrontate a SHA: 12 identiche, 16 soltanto indietro, 4 divergenti, nessun errore nel campione autenticato. Per tutti e 13 esistono altre pagine. Il confronto di ascendenza non è un confronto di equivalenza delle patch. SHA-256 del bundle ricostruito dal log: `7b8f5072b53c3a237d8c21a905b47a3cb135ce48147747aeb414868b7616a417`.
- **[neilcawse/craft-libs](https://github.com/neilcawse/craft-libs/commit/203b1c83c799c9941b83871f2951a353b5edc074):** candidato più rilevante fra le divergenze. [ddcbd7b](https://github.com/neilcawse/craft-libs/commit/ddcbd7bbed5162b0023666c29d06c2b5d0d82a82) separa il tracciamento degli spostamenti per le caselle di testo: **PORT da collaudare**, non applicabile direttamente ai due pin provati. [5ce40e6](https://github.com/neilcawse/craft-libs/commit/5ce40e623949260bb4ba5003983b3808d0e3d6fc) preserva formati numerici personalizzati, ma dichiara di portare una modifica upstream: prima verificare equivalenza, non acquisirlo come novità. [a3c452f](https://github.com/neilcawse/craft-libs/commit/a3c452f373b4ae135de04a4370ef73b68820e9c3) omette l'attributo ridondante a colonna singola: priorità inferiore, non è una lacuna del test sulle revisioni. Né questi tre diff né i relativi inversi si applicano automaticamente ai due pin: nessun cherry-pick.
- **Altri fork divergenti:** [oturcot/mailcraft 2db4200](https://github.com/oturcot/mailcraft/commit/2db4200a9cf4225a99fbf22caa758196cfb21dd3) tratta mailbox quotate/internazionalizzate nel livello applicativo; possibile oracolo di fixture, non sostituto della libreria MIME. [gdd-ai-pdf 38a37f1](https://github.com/huan1992929/gdd-ai-pdf/commit/38a37f11920d708943a16a9ab658c07a12b868a4) modifica branding, lingua e distribuzione, non il motore PDF acquisibile. [jooray/artcraft](https://github.com/jooray/artcraft/commit/c7a66ffcdcb8ccb3dd2cccd28b7a40ce08de5c63) è una derivazione provider/UX, fuori nucleo.

**Prossimo gate, non decisione definitiva:** fixture stabili per spostamenti OOXML tra storie,
compatibilità macOS/ARM64 e contratti minimi del futuro `r33d`; poi test con le sole feature davvero
necessarie, ripetizione mirata delle prestazioni e pacchetto di attribuzioni. Nessun uso di provider a
pagamento, di artefatti esterni non autorizzati, o di materiale operativo riservato.

Il passaggio originale con clone parziale e download Git di un manifest per volta è stato interrotto per lentezza dopo l'inventario iniziale. Il fallback ha separato censimento e ref Git, confronto API in CI e lettura Git dei quattro fork divergenti. Le evidenze indicano quale via ha prodotto ciascun risultato.
