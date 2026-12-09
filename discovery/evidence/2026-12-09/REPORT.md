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
