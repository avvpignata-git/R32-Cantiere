# T16 — Contratto Codex del raccordo Rust

La richiesta generata dal pacchetto Rust e le quattro risposte del processo fittizio soddisfano i cinque schemi JSON ufficiali generati da Codex CLI 0.172.0-alpha.2. Il confronto ha individuato quattro lacune nelle risposte sintetiche: stato e lista elementi del turno, identificatore del testo parziale, identificatore del messaggio definitivo e timestamp di completamento. Le fixture sono state corrette; non si è cambiato il parser di produzione né collegato un modello.

| Schema | Esito | Mutazione che deve fallire |
| --- | --- | --- |
| TurnStartParams | OK | senza input |
| TurnStartResponse | OK | senza turn.items |
| AgentMessageDeltaNotification | OK | senza itemId |
| ItemCompletedNotification | OK | senza item.id |
| TurnCompletedNotification | OK | senza turn.items |

Nove regressioni passate, incluso zero invii con progetto o revisione errati e nessun rientro se la revisione cambia. Linux, Rust 1.100.1, Node 24.24.0, Python 3 con jsonschema Draft 7, namespace senza rete. Nessun prompt, modello, account o dato reale. Lo schema è generato a ogni ripetizione, non vendorizzato. La conformità riguarda queste forme osservate, non l'ordine o l'insieme degli eventi di una sessione reale.

Dalla radice del ramo:
```sh
bash discovery/v2/qualification/codex-wire/qualify_pipe_schema.sh NODE RUSTC CODEX PYTHON_CON_JSONSCHEMA
bash discovery/v2/qualification/codex-wire/qualify_pipe_lab.sh NODE RUSTC
```

Passo successivo già avviato: l'App Server locale ufficiale ha accettato l'inizializzazione via stdio senza rete, ma non ha aperto il thread effimero: il sandbox interno non riesce a inizializzarsi nell'isolamento cloud. Non è stato lanciato un turno, né ridotto l'isolamento. Il prossimo confronto va eseguito sul percorso supportato del PC, in un progetto fittizio e senza prompt, prima di proporre la prova live.
