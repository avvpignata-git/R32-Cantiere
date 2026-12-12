# G0 · Prova delle quote incluse

9 dicembre 2026. Evidenza distinta per provider, con dati sintetici.

| Passo | Antigravity | Codex |
| --- | --- | --- |
| Protocollo | Evidenza T16 riprodotta in cloud: CLI 1.5.27, ACP 1 e oauth-personal. Profilo vuoto: session/new rifiutata. | Ripetuto in cloud dal commit 8b83360eab1510a20d3318188e34286a96ccff16: handshake positivo, quota senza login rifiutata e profilo vuoto respinto. |
| Accesso | Atteso login personale Google AI Pro nel client ufficiale. CLI ufficiale acquisita nel runner cloud; prova offline riprodotta con rete isolata. | Atteso login ChatGPT nel profilo dedicato della CLI ufficiale. |
| Prompt, quota, addebito | Da verificare dal vivo. | Da verificare dal vivo. |

Prima della prova Antigravity, verificare nel client ufficiale piano, quota disponibile e impostazione che esclude l'uso dei crediti oltre quota. Per Codex, usare solo un profilo dedicato con login ChatGPT ufficiale e rilevare il contatore con probe_codex_offline.py --chatgpt-profile. Verificare quota inclusa disponibile e assenza di passaggio a crediti aggiuntivi o API a consumo prima di fare inferenza.

Per ciascun canale, acquisire la quota prima e dopo un unico prompt sintetico («Rispondi soltanto R33-G0-OK») senza file o strumenti. Annotare modello, orario UTC, finestra e riscontro separato di crediti/addebiti. Un contatore immutato o arrotondato lascia la prova della quota inconclusa. Pubblicare solo evidenze prive di identificativi, credenziali e dati di fatturazione personali.

Fonti: https://antigravity.google/docs/plans/ e https://learn.chatgpt.com/docs/app-server.

Il 9 dicembre il download ufficiale 1.5.27 ha superato la verifica SHA-512 dal manifest T16. Eseguendo il probe T16 con rete isolata, stdio ha negoziato ACP 1; profilo vuoto e session/new hanno restituito -32000. Nessun login, prompt o verifica di fatturazione. Codex CLI espone il login ufficiale tramite codice dispositivo; nessun accesso avviato in questo ciclo.

## Accessi ufficiali nell'ambiente cloud dedicato

- Antigravity: avviare la CLI ufficiale agy in una sessione interattiva dedicata e scegliere Google OAuth personale. Completare il flusso ufficiale proposto dalla CLI. Verificare che l'account sia quello Google AI Pro e che l'uso di crediti oltre quota sia disattivato. https://antigravity.google/docs/install/
- Codex: nel profilo Codex dedicato avviare codex login --device-auth. Se necessario, abilitare l'accesso con codice dispositivo nelle impostazioni di sicurezza ChatGPT. Il titolare completa l'accesso sulla pagina ufficiale; eseguire poi il probe in sola lettura. https://developers.openai.com/codex/auth/

Avviare i flussi quando il titolare può completarli nella stessa sessione di prova. Nessun codice temporaneo o cache OAuth nel repository. Il runner usato per la prova offline è effimero: il binario Antigravity va ripristinato dal manifest T16 e verificato prima del collaudo.

## Verifica ripetibile del 10 dicembre

Su Linux amd64, passare al comando `sh harness-g0/verify_offline.sh /percorso/archivio-ufficiale.tar.gz` l'archivio Antigravity 1.5.27 indicato nel manifest T16. Esito cloud sul commit 32373f52ff0210fac25aceb4e639357f1d33358d: archivio autentico accettato, ACP 1 e Codex raggiungibili, due test simulati Codex superati. Una fixture alterata è stata respinta al controllo SHA-512 prima di qualsiasi invocazione Python dei client, verificata con un eseguibile sentinella. Questa è evidenza offline, senza autenticazione, prompt o verifica di fatturazione.
