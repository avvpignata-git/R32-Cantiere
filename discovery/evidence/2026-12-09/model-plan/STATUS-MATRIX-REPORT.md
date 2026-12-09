# R33 T16 | Diagnostica comune dei piani modello
9 dicembre 2026 · Qualificazione sperimentale · Linux x86_64

## Esito
La matrice legge solo i tre artefatti offline già pubblicati di Codex, Antigravity e Claude Code, limitati a 8 KiB ciascuno e vincolati alle impronte esatte revisionate. Nei tre casi il client nativo ha chiesto autenticazione nel profilo vuoto: è un'osservazione storica, non uno stato di sessione corrente. Per Antigravity e Claude Code la versione è nei rispettivi artefatti. La versione di Codex non è nel suo JSON: la matrice non la attribuisce all'output.

Le evidenze non confermano un account, una quota residua o l'assenza di addebiti. La matrice non offre alcun invio, nemmeno se il file dichiara di avere un piano pagato o di consentire l'uso. Distingue file assente, illeggibile, troppo grande, non revisionato ed evidenza storica attesa; non stampa i contenuti sorgente. I digest vincolano i campioni al codice revisionato, non sono attestazioni firmate dai fornitori. Non è un sistema di autorizzazione né un controllo in tempo reale.

## Riproduzione
Dalla radice del checkout, con Python 3 e senza dipendenze esterne:

```sh
python3 -B discovery/v2/qualification/model-plan/status_matrix.py
python3 -B -m unittest discover -s discovery/v2/qualification/model-plan -p test_status_matrix.py -v
```

Sette gruppi superati in namespace di rete isolato. Due esecuzioni della matrice danno gli stessi byte. Casi: campioni reali storici, file mancanti o illeggibili, falsa dichiarazione di piano, versione non revisionata, limite byte e distinzione rigorosa tra booleani, numeri e campi mancanti. Nessuna inferenza, autenticazione, spesa o modifica a main.

## Successivo: Antigravity sul client nativo
Nel profilo vuoto e in isolamento, il binario ufficiale Antigravity CLI 1.5.27 accetta `--sandbox --include-default-customizations=false` insieme alla modalità ACP e continua a richiedere autenticazione. Il test non prova che gli strumenti integrati siano disattivati durante una sessione autenticata. Il protocollo trasporta il comando attraverso la CLI; non assumere che lo stato dell'app desktop dimostri l'account, la configurazione o la tariffazione della CLI. Verificare [ACP Google](https://antigravity.google/docs/cli/acp/) e [condizioni di quota](https://antigravity.google/docs/plans/#overages) sul percorso effettivamente usato, senza copia di credenziali, chiavi API o fallback. Prima di ogni prova reale occorre confermare il percorso a quota inclusa e il limite sugli strumenti per la sessione effettiva.
