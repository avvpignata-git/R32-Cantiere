# R33 · Preflight dei fascicoli sintetici F1–F3

**Esito:** pacchetto integro e separabile per il collaudo; nessuna valutazione di qualità dei modelli.

- Verificati 34 membri dello ZIP senza duplicati, percorsi esterni o collegamenti simbolici. Ricalcolati e confrontati i 24 SHA-256 dei testi delle fonti. Per ogni fascicolo: sette fonti iniziali, una di fase 2 e le sei configurazioni A–F con lo stesso incarico e le stesse regole.
- Separati 27 JSON di input da quattro file riservati al valutatore. Gli script dell'archivio non sono stati eseguiti. Il generatore contiene le risposte attese e il controller lo importa: né gli script né lo ZIP intero sono materiale da esporre a chi risponde. I 54 slot nel CSV costituiscono un piano, non risultati.
- Per la prova reale montare solo il fascicolo, la modalità e la fase ammessi; non condividere l'intero albero di staging. Supervisore indipendente, con accesso proprio alle fonti. Spetta alla Direzione Cantiere stabilire ordine, ripetizioni, limiti e criteri di arresto. Nessun prompt inviato, nessuna quota o latenza misurata.

## Controllo indipendente della PR #6

Al commit `bba63d6b1dd0419547d825cffe2f98ffcdca21bf` il [job di qualifica](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/49080195966/job/150973234279) termina con `ModuleNotFoundError: No module named 'cloud_qualification'`. L'import fallisce prima delle asserzioni: questo tentativo non stabilisce un esito del prototipo. Non sostituisce le verifiche di comportamento già registrate. Prossimo passo: controllare percorso di importazione e corrispondenza tra file attesi dal job e checkout effettivo, senza modificare la PR.

C1 Workspace è distinto da questo confronto: kit già pronto, nessun invio, accesso Notebook dello Studio non ancora verificato.
