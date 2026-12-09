# R33 Discovery — T16 | versione integrata Bash + Python

## Esecuzione

Richiede Python >= 3.11, Git, GitHub CLI aggiornato, autenticazione GitHub (`gh auth status`), rete verso GitHub e, facoltativamente, REA CLI installato e fissato a una versione verificata.

    ./discover.sh --forks-per-repo 10 --max-commits 100 --out evidence/run-001

Per una prima ricognizione ridotta usare 2 fork e 20 commit. Il launcher Bash avvia un unico motore Python: il censimento Bash originale è incorporato in Python, senza duplicare le chiamate API. Il programma censisce tutti i repository pubblici dell'organizzazione, pagina i fork diretti, poi seleziona per data di ultimo push, senza usare le stelle nel ranking. I target predefiniti sono craft-libs, wordcraft, pdfcraft, mailcraft, figcraft, gridcraft, craft-anything, artcraft-services, craft-launcher, deckcraft, designcraft, note-craft e morluto/rea. Sono nomi da verificare: gli errori (inclusi repository assenti o privati) sono registrati, non interpretati come assenza di contributi. I trasferimenti sono seguiti quando GitHub restituisce il nome canonico. Per il solo censimento usare `./discover.sh --inventory-only --out evidence/inventory`. Per restringere i target usare `--repo craft-libs --repo morluto/rea`. Il branch predefinito è recuperato dinamicamente; il confronto Git è fissato a SHA. I file TSV conservano l'inventario completo dei fork attivi e indicano il campione selezionato. Nessuna ricerca automatica esaustiva delle organizzazioni non collegate o dei branch secondari. Non censisce tutti i branch o i fork indiretti. Il limite di commit è per fork. Le date di push non provano modifiche originali. I commit equivalenti upstream sono esclusi mediante git rev-list --cherry-pick; i merge non sono classificati. La selezione è euristica, non esaustiva.

REA è facoltativo e opera su un artefatto locale esplicitamente autorizzato:

    ./discover.sh --forks-per-repo 2 --rea-artifact /absolute/path/to/authorized.zip --out evidence/run-002

Il binario REA può essere indicato con --rea-bin /absolute/path/to/rea. Non viene installato automaticamente. Il comando usa inspect-artifact --json, conserva l'impronta SHA-256 e il risultato, oppure registra il fallimento. Non scaricare o eseguire binari non fidati. Eseguire anche l'ispezione statica in un ambiente isolato. Non conferire a processi di compilazione di terzi il token GitHub o credenziali dello Studio.

## Output

- storytold_repos.tsv, forks_<owner>__<repo>.tsv: censimento tabellare del precedente Bash, senza troncamento arbitrario della lista.
- divergences.json / divergent_forks.tsv: confronto Git con merge base, ahead e patch non equivalenti; include errori distinti.
- org.json / inventory.json: inventario GitHub e metadati.
- forks.json: upstream fissato a SHA, fork censiti e campione selezionato.
- modules.json: manifest, SHA, licenza dichiarata, dipendenze dirette, GUI obbligatoria apparente, feature, file di test e priorità.
- commits.json: SHA, merge base, percorsi modificati, moduli e priorità.
- rea.json e rea-*.json: ispezioni REA esplicitamente richieste.
- errors.json: fallimenti e limiti; non considerarli assenza di risultati.
- REPORT.md: classifica statica per la revisione.
- qualified.json: intenzionalmente vuoto fino a prove indipendenti.

## Gate per qualificare una acquisizione

La priorità statica non dimostra l'effettiva riutilizzabilità. Il revisore deve esaminare diff e comportamento, licenza e attribuzioni effettive incluse quelle transitive, dipendenze risolte e feature effettive (cargo metadata, cargo tree), compilazione e test su runner isolato senza segreti, fixture di dominio R33, integrazione con r33d e confronto con upstream. I test su Linux non dimostrano compatibilità Apple. Classificare ACQUIRE, EXTRACT, PORT, REIMPLEMENT, REJECT o CANTIERE-only. Per ciascun modulo/commit qualificato registrare SHA, comandi effettivi, target, toolchain, lockfile, esiti, evidenze, licenza, residuo di integrazione e revisore. Non aggiungere candidati a qualified.json sulla sola base del punteggio. Il programma non esegue cargo build/test né codice dei repository acquisiti. Le dipendenze GUI rilevate sono soltanto dirette: anche feature default, alias e dipendenze transitive richiedono controllo. I risultati REA non promuovono automaticamente un modulo.

Eseguire in directory dedicata: il programma scrive o sostituisce i report in --out. Non modifica il repository R33, non apre PR e non installa software. La ricognizione completa può richiedere molte chiamate API e fetch; ridurre il campione se necessario. Conservare gli errori e i report per rendere verificabile il perimetro effettivamente analizzato.

## Verifica locale

    python3 -m unittest -v test_discovery.py

Le prove sintetiche verificano il censimento, i branch dinamici, la selezione senza stelle, il confronto di patch equivalenti e il rilevamento dei crate. Non costituiscono una verifica live di GitHub/REA o una qualificazione di codice ArtCraft. Per non cancellare acquisizioni già qualificate, usare una directory di output nuova per ciascuna esecuzione.

## Esecuzione cloud T16

Questa copia è derivata dall’allegato `R33_Discovery_merged.zip` (SHA-256
`91debadbaa5c239b05f7b816efd5d7e4c2b5b49f0f592a3857ffce2548eb8896`).
La modalità predefinita qui documentata usa l'API pubblica GitHub senza login;
`R33_GITHUB_MODE=gh` mantiene l'opzione di sola lettura tramite GitHub CLI.
`--fork-pages N` delimita le pagine per target e distingue la copertura
parziale; `--upstream-only` salta le liste fork; `--all-org` estende il campione
agli upstream attivi dell'organizzazione. Il ramo non configura job a
pagamento, scansioni di applicazioni di terzi o automazioni con scrittura.

`evidence_import.py` accetta solo JSON locale per REA/Craft Anything e
mantiene l'identificativo sorgente distinto da SHA-256 R33. Non esegue
quanto riportato nell'evidenza, non autentica la fonte e non pretende di
implementare JCS. Provenienza, flag e output restano dati non attendibili.
`python3 -m unittest -v` esegue gli smoke test sintetici.
`qualification/prepare.py` prepara workspaces ridotti da revisioni immutabili
dei sorgenti. Nessun crate di terzi viene incorporato in questo branch.
