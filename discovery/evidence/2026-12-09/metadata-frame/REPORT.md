# R33/T16 | Inserimento dei soli riferimenti di evidenza nello snapshot Frame

**Esito:** su Linux x86_64 il prototipo di passaggio da REA o Craft Anything pubblica in un solo snapshot un lotto di riferimenti. In caso di record incompleto, l'intero lotto è rifiutato, senza modificare lo snapshot precedente. È un collaudo del formato sintetico T16, non un'integrazione con la vista Work o una scelta dello schema R33.

## Cosa passa nel Frame

- Solo ID locale opaco, sorgente enumerata, revisione fissata, impronta dell'involucro R33, impronte degli artefatti d'ingresso, stato non fidato e assenza di verifica dell'ID sorgente. Nessun campo di testo controllato dalla sorgente, neppure l'identificatore dichiarato.
- Una sentinella nel campo dell'ID passava nella proiezione iniziale benché il corpo fosse escluso. Il test di regressione contro la CLI dimostra che la proiezione nuova non conserva sentinelle in ID, nome, operazione o corpo. Digest e riferimenti non sono firme né anonimizzazione; l'artefatto resta fuori dal Frame.
- Una ripetizione esatta viene accorpata; ingressi con byte diversi ma stesso involucro mantengono impronte separate nello stesso riferimento. REA e Craft Anything con lo stesso ID dichiarato danno riferimenti distinti; così pure due involucri R33 diversi. Ordinamento stabile a parità di generazione e contenuti.
- Limiti sperimentali: 32 record, 2 MiB di byte in ingresso per lotto e limiti del singolo import, 1 MiB per lo snapshot. La CLI viene invocata una sola volta dopo la verifica del lotto. La proiezione non apre allegati né accede a servizi o archivi di produzione.

## Evidenze e riproduzione

- Fresh build isolata Linux x86_64: 7 gruppi di test del lotto, più la regressione dell'ID dichiarato, il test Rust dello snapshot e 6 prove CLI preesistenti. Osservati rifiuto dell'intero lotto, assenza di file nuovo se il lotto è invalido, scrittura privata e sostituzione del file alla generazione successiva. Simulato un errore di destinazione: nessun file alterato. Questo non dimostra l'esito di ogni possibile errore I/O o interruzione successiva al rename.
- Il runner macOS ARM64 dedicato esercita questo stesso lotto su macchina standard gratuita; il risultato è associato al commit di lancio, non desunto dalle vecchie Actions T16. Nessun benchmark su dati reali.
- Sorgente Rust: [craft-atomic al pin 3276492](https://github.com/storytold/craft-libs/tree/32764922248316a8888aa68721cda80c368d505b/crates/atomic), MIT OR Apache-2.0; stessa chiusura del [precedente test CLI](https://github.com/avvpignata-git/R32-Cantiere/blob/ed8a146a717ede4c94db78f80d5fcb5a4222a209/discovery/evidence/2026-12-09/snapshot/CLI-REPORT.md). Python usa solo la libreria standard e l'importatore T16. Nessun componente upstream ridistribuito.
- Ricompilare la CLI con `R33_CLI=1` tramite `discovery/v2/qualification/snapshot/run.sh` (cache Cargo dedicata e pin precisi), poi lanciare `bash run_batch.sh /percorso/t16_snapshot_cli [path/discovery/v2]`. Il runner usa un ambiente senza rete e una home temporanea. L'archivio Drive include la versione dell'importatore per ripetere la prova anche passando la directory scompattata come secondo argomento.

**Lotto successivo avviato:** due salvataggi sintetici mostrano il limite della CLI: la generazione 1 viene accettata dopo la 2. La sostituzione atomica non impedisce a una scrittura vecchia di prevalere. Prossima prova: controllo della generazione attesa, protetto fra processi cooperanti in locale.
