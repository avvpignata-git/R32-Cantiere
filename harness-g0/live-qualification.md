# G0 · Prova delle quote incluse

9 dicembre 2026. Evidenza distinta per provider, con dati sintetici.

| Passo | Antigravity | Codex |
| --- | --- | --- |
| Protocollo | Evidenza T16 acquisita: CLI 1.5.27, ACP 1 e oauth-personal. Profilo vuoto: session/new rifiutata. | Ripetuto in cloud dal commit 8b83360eab1510a20d3318188e34286a96ccff16: handshake positivo, quota senza login rifiutata e profilo vuoto respinto. |
| Accesso | Atteso login personale Google AI Pro nel client ufficiale. CLI assente nel runner corrente. | Atteso login ChatGPT nel profilo dedicato della CLI ufficiale. |
| Prompt, quota, addebito | Da verificare dal vivo. | Da verificare dal vivo. |

Prima della prova Antigravity, verificare nel client ufficiale piano, quota disponibile e impostazione che esclude l'uso dei crediti oltre quota. Per Codex, usare solo un profilo dedicato con login ChatGPT ufficiale e rilevare il contatore con probe_codex_offline.py --chatgpt-profile. Verificare quota inclusa disponibile e assenza di passaggio a crediti aggiuntivi o API a consumo prima di fare inferenza.

Per ciascun canale, acquisire la quota prima e dopo un unico prompt sintetico («Rispondi soltanto R33-G0-OK») senza file o strumenti. Annotare modello, orario UTC, finestra e riscontro separato di crediti/addebiti. Un contatore immutato o arrotondato lascia la prova della quota inconclusa. Pubblicare solo evidenze prive di identificativi, credenziali e dati di fatturazione personali.

Fonti: https://antigravity.google/docs/plans/ e https://learn.chatgpt.com/docs/app-server.
