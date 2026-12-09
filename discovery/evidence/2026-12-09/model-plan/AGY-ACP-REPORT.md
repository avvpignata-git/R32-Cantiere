# R33/T16 | Verifica locale di Antigravity ACP

9 dicembre 2026. Qualificazione sperimentale, nessuna scelta architetturale.

**Esito:** su Linux x86_64 il binario Google Antigravity CLI 1.5.27 risponde su stdio, negozia ACP 1 e pubblicizza `oauth-personal`. Con HOME vuota, `session/new` è rifiutata con `Authentication required` (JSON-RPC −32000). Non sono stati inviati `authenticate` o `session/prompt`, né usati strumenti, server MCP, credenziali o quota. L'esito dimostra il collegamento al client ufficiale e il rifiuto senza accesso, non il diritto a usare il piano del titolare.

## Provenienza e riproduzione

- [Distribuzione ufficiale Google](https://antigravity.google/download). L'installer ufficiale è stato ispezionato come testo, non eseguito. Il suo [manifest Linux amd64](https://antigravity-cli-auto-updater-974169037036.us-central1.run.app/manifests/linux_amd64.json) ha fornito URL e digest; `agy-release-linux-amd64.json` conserva la versione osservata, senza redistribuire il binario. Il digest verifica l'integrità rispetto al manifest HTTPS, non è una firma indipendente.
- Scaricare l'archivio via HTTPS dall'URL immutabile registrato nel manifest allegato; confrontare SHA-512 con il valore registrato. Estrarre **solo** il membro `antigravity` in un file eseguibile locale (non installare nel profilo). Con Python 3, `bwrap` e user/network namespaces Linux disponibili, eseguire `python3 probe-agy-linux.py /percorso/agy`. La prova usa UID in namespace, rete separata, un filesystem minimo, home e progetto effimeri vuoti, e telemetria disabilitata.
- Due esecuzioni indipendenti del protocollo hanno restituito il medesimo esito. Lo script conservato emette solo dati di prova selezionati.
- [ACP documentato da Google](https://antigravity.google/docs/ide/extensions/acp/): login personale, aziendale, chiave API e Agent Platform sono percorsi distinti. La risposta li pubblicizza, ma R33 non deve passare automaticamente da uno all'altro.

## Condizione per la prova con abbonamento

Usare OAuth personale dal client originale solo con consenso e piano verificati. Controllare prima che gli addebiti oltre quota siano disattivati ([piani/overage Google](https://antigravity.google/docs/plans/)), poi fare una sola richiesta sintetica senza file o strumenti e confrontare il consumo nel piano. Se il piano non è verificabile o è esaurito, non inviare la richiesta. Nessuna chiave API, nessun accesso a cache di token e nessun passaggio automatico a un'altra modalità.

In attesa di questo passaggio, è ripresa la comparazione del manifest allegati EML con un oracolo Python indipendente. Il primo campione ha tre allegati sintetici: due nomi uguali e un nome con Unicode e componenti di percorso. Non sono stati aperti allegati o consultate caselle.
