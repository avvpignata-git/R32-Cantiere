# R33/T16 | Claude Code: prova del client originale e confini della quota

**Esito:** il binario ufficiale Linux x86_64 di Claude Code 2.1.332 risponde a `auth status --json` con `loggedIn: false`, `authMethod: none` ed exit 1 in un profilo vuoto. `apiProvider: firstParty` appare anche da disconnesso: da solo non attesta login, diritto alla quota o fatturazione. Due ripetizioni identiche. Nessun login, prompt, modello, tool o account toccato, e nessuna quota consumata.

## Per il controllo con le quote esistenti

- [Uso di Claude Code con Pro, Max o Ultra](https://support.claude.com/it/articles/11145838-usa-claude-code-con-il-tuo-piano-pro-max-o-ultra): un abbonamento idoneo può alimentare il client originale. Una chiave API esplicita può invece indirizzare i costi all'API. Per R33: non inserire chiavi e non fare fallback automatico. I crediti API eventualmente inclusi sono comunque un percorso distinto, non prova dell'utilizzo della quota del piano.
- [Uso del Claude Agent SDK con il piano](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan) e [condizioni documentate per Claude Code](https://code.claude.com/docs/en/legal-and-compliance). La prova ammissibile è sul client del titolare, con accesso gestito da Anthropic; questo non autorizza R33 a raccogliere token o intermediare accessi consumer per terzi.
- Stato delle tre prove: Codex App Server, Antigravity ACP e Claude Code originale raggiungibili offline nei rispettivi test; nessuno dei tre ha ancora esercitato una quota reale. Non è emersa la necessità di acquistare un altro piano per proseguire in laboratorio. Per misurare la quota reale occorre un account idoneo, la conferma del titolare e una verifica che i consumi extra siano disattivati prima di inviare una sola richiesta sintetica.
- Il cantiere Frame è accantonato; questo lotto riguarda il bordo client/abbonamento e non duplica il confronto di orchestratori nel T17 di Work.

## Riproduzione

- [Distribuzione ufficiale Anthropic](https://code.claude.com/docs/en/overview): lo script di installazione pubblico è stato letto, non eseguito. Il canale stabile al momento della prova ha indicato la versione registrata in `claude-release-linux-x64.json`. Scaricare solo dal suo URL HTTPS e verificare dimensione e SHA-256, ricavati dal manifest ufficiale di quella versione. Il checksum non è una firma indipendente. Nessun binario redistribuito.
- Con Python 3, Linux con namespace utente/rete, e bubblewrap: `python3 probe-claude-linux.py /percorso/claude`. Il programma vede solo il filesystem minimo e una home temporanea vuota; variabili del processo cancellate, rete assente. Si invocano solo `--version` e `auth status --json`, senza leggere profili utente o conservare il JSON contestuale originale.
- Lotto successivo già avviato: prova del controllo che lega il via libera a un solo fornitore e profilo, con scadenza, costi extra disattivati e nessuna chiave API. Due gruppi su dati sintetici già passati. Il codice non invoca provider e una simulazione non vale come autorizzazione o prova di quota effettiva.
