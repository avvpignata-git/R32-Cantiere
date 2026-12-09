# R33 T16 | Antigravity: controllo quota dalla CLI

**Esito:** Antigravity CLI 1.5.27 espone `agy usage --json`, comando di consultazione, ma in un profilo non autenticato non restituisce alcun dato di quota. Vedere in output «login richiesto» non dimostra né che i crediti extra siano disattivati né che i limiti sugli strumenti siano effettivi.

## Prova riproducibile
Su Linux x86_64, la CLI ufficiale già verificata è stata eseguita con profilo temporaneo, progetto vuoto, configurazione montata in sola lettura, ambiente ripulito e namespace senza rete. Nessuna credenziale, richiesta al modello o spesa. Per ogni prova `inotify` ha registrato apertura e lettura del file sintetico montato al percorso documentato. Non è stato osservato l'uso dei valori dopo l'autenticazione.

| Configurazione sintetica | Riscontro |
|---|---|
| Extra esplicitamente off, modalità non-auto e dinieghi | File letto; nessun JSON quota; login richiesto, exit 1 |
| Controllo negativo: extra esplicitamente on | Stesso esito |
| Controllo negativo: JSON invalido | Stesso esito |

Le due ripetizioni coincidono. Esecuzione dalla cartella del codice con `python3 -B agy_quota_probe.py /percorso/agy` (richiede Linux, bubblewrap e unshare). Il risultato non usa una traccia ptrace: il terminale nega ptrace; l'osservazione è stata ottenuta con inotify sul solo file di prova. Il controllo negativo «on» esiste soltanto come file temporaneo in sandbox senza rete. Non impostarlo su un account.

## Implicazione per la prova reale
La [CLI Google](https://antigravity.google/docs/cli/reference/) ha un'opzione separata [Use AI Credits](https://antigravity.google/docs/cli/credits/), da controllare nel profilo CLI effettivo, non dedurre dall'app. Prima di un'eventuale inferenza verificare in quel profilo account idoneo, configurazione effettiva non-auto, crediti extra off, nessuna chiave/API, quota residua per il modello, limiti effettivi sugli strumenti e consenso a una singola prova. Le [regole di permesso](https://antigravity.google/docs/cli-permissions/) del file sintetico sono una configurazione candidata, non una garanzia per il processo autenticato. Non condividere output integrali con dati account.

Lotto successivo già avviato: primo controllo locale su configurazione sintetica di proprietà del progetto. Quattro test superati: forma attesa, booleano esatto, duplicati/override di fornitore e incompletezza/conflitto nei dinieghi. Non legge profili reali e non attiva la CLI. Prossimo passaggio: collegare il controllo al runner sintetico prima dell'avvio e verificare che una configurazione alterata non crei neppure un sottoprocesso.
