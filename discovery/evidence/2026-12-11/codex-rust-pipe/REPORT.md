# R33/T16 — uscita effettiva del nucleo sul trasporto di prova

**Risultato:** la proiezione Rust originale ha emesso un incarico fittizio con procedura, contesto e prossimo passo. Il raccordo lo ha inviato via stdin a un processo di prova separato e ha riacquisito da stdout la sola risposta completa con la giusta identità di lavoro. Nessuna copia manuale e nessun provider.

- Un invio JSONL, quattro messaggi di risposta. Il testo parziale non torna come risultato; l’uscita finale contiene «È qui. Prossimo passo: confronta la nota.».
- Un riferimento di un altro progetto non compare nel messaggio inviato. Progetto o revisione errati in ingresso: zero invii e nessun processo avviato. Se la revisione cambia nel frattempo, il ritorno non viene accettato.
- Tre prove di composizione più sei regressioni di formato passate su Linux x86_64, Rust 1.100.1, Node 24.24.0, ambiente a rete isolata. La fixture subprocess è fissa, non un modello e non un runtime generico. Il trasporto di banco attende l’uscita del processo e non gestisce ancora un server persistente o finestre di streaming.

Riproduzione da ramo: `bash discovery/v2/qualification/codex-wire/qualify_pipe_lab.sh <node> <rustc>`. Il passo successivo è confrontare i frame con il protocollo [Codex App Server](https://learn.chatgpt.com/docs/app-server) realmente generato dalla CLI ufficiale: già estratto lo schema 0.172.0-alpha.2 da un HOME vuoto senza rete, e verificati i campi obbligatori di tre messaggi. Occorre la verifica formale dei frame e dei messaggi aggiuntivi prima di dichiarare il raccordo pronto per una prova live.

**Antigravity Free, preparazione separata:** la CLI Google 1.5.27 già verificata avvia la lettura quota nel profilo dedicato e non autenticato; risponde che occorre fare il login. Il profilo non contiene credenziali. È in verifica un passaggio privato dal browser ufficiale alla stessa sessione della CLI; niente user-code in chat, Chuwi, chiavi o addebiti. [Uso quota CLI](https://antigravity.google/docs/cli/commands/usage/). Nessun login o prompt inviato, nessuna quota Free attestata.
