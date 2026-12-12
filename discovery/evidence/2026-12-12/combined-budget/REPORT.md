# R33 · Limiti combinati del contesto, banco offline

**Esito:** su un incarico fittizio, testo obbligatorio intero o nessun pacchetto. Per gli estratti facoltativi, il banco scarta quello fuori soglia e può includere quello successivo. Non conta per un profilo sconosciuto né per un progetto errato.

| Prova | Byte del messaggio | Token locali |
|---|---:|---:|
| Sette livelli obbligatori | 994 | 284 |
| Con estratto x1 | 1.343 | 402 |
| Con estratto x2 | 1.343 | 375 |

Con limite locale 375, x1 e x2 occupano gli stessi byte ma x1 è escluso e x2 è ammesso integralmente. Nel caso obbligatorio il pacchetto interno è di 739 byte, il messaggio è di 994 byte e la riga di trasporto è di 1.426 byte. Le quattro soglie esatte passano insieme; abbassarne anche una di un'unità blocca la consegna. I controlli di byte precedono il conteggio. Le fonti di un altro progetto e le bozze restano escluse.

**Evidenze:** 4 nuovi test Rust + 7 regressioni, Cargo bloccato e senza rete, dai sorgenti Git puliti. Una seconda preparazione via Node (il reale makeTurn del banco) e conteggio via Python tiktoken riproduce misure e conteggi della tabella. Non ri-serializzare il JSON di contesto prima del confronto: riscrivere gli escape cambia il testo trasmesso e può cambiarne il conteggio.

Il conteggio riguarda il testo del messaggio in un unico formato di prova, con vocabolario locale o200k_base bloccato e tiktoken-rs 0.12.0. Non è il contatore, la quota o il costo di alcun servizio. Nessuna chiamata a modelli, nessun fornitore autenticato, nessun dato professionale e nessuna nuova dipendenza operativa. Il profilo è esplicito, non ricavato dal nome del modello.

**Ripetizione:** `bash discovery/v2/qualification/token-budget/qualify_combined.sh CARGO RUSTC CARGO_CACHE` con percorsi assoluti e cache del precedente confronto. Per il controllo indipendente, in una cartella temporanea copiare context_wire.rs, context_projection.rs e transport_budget.rs da harness-matching; copiare wire.mjs da codex-wire e gli script oracle.mjs e oracle.py allegati a questo rapporto. Nella stessa cartella, con rete disabilitata e la cache o200k_base già inizializzata: eseguire `rustc --edition=2024 context_wire.rs -o projection`, `./projection > optional.jsonl`, `node oracle.mjs > message.jsonl`, `python3.12 -I oracle.py WHEEL_DIR`. Versioni, asset, lock e hash sono già documentati nel confronto token-differential.
