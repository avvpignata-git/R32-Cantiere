# T16 — Contratto Codex, confronto fra due release

Le fixture effettive del raccordo Rust e la nuova coppia richiesta/risposta fittizia di apertura soddisfano sette schemi v2 su due versioni: CLI cloud 0.172.0-alpha.2 (schemi rigenerati), e commit ufficiale [39d015f](https://github.com/openai/codex/tree/39d015fba8c5c9c732be87450a28062a3d51ca1f) della [release 0.177.0-alpha.2.1](https://github.com/openai/codex/releases/tag/rust-v0.177.0-alpha.2.1), stessa versione identificata sul PC Windows. Per ciascuna versione, sette mutazioni non conformi sono respinte. Quattro test del trasporto fittizio sono passati in rete isolata.

Uno schema corretto non garantisce il contesto richiesto: una risposta in sola lettura ma con rete abilitata è strutturalmente valida. Il probe ora la rifiuta, come rifiuta una directory diversa da quella di prova. Queste sono protezioni del collaudo, non nuove funzionalità dell'harness.

Ripetizione dalla radice del ramo:
```sh
bash discovery/v2/qualification/codex-wire/qualify_release_contract.sh NODE RUSTC CODEX PYTHON_CON_JSONSCHEMA
```

Solo l'acquisizione dei sette file da GitHub richiede rete, con commit e SHA-256 fissati. La verifica avviene senza rete. Nessun dato del PC o dell'account esposto; nessun prompt. Il binario ufficiale Linux 0.177.0-alpha.2.1, verificato con il digest di release, si avvia ma non supera la creazione della sessione: stesso arresto del sandbox interno. Questo non è un esito Windows. Il test indipendente è pronto su runner GitHub standard pubblico (gratuito [secondo GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions)), solo T16, permessi vuoti, profilo vuoto e nessun turno. Nessun esito CI dichiarato qui.
