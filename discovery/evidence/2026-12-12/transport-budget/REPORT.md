# R33 · Budget del contesto, misurato fino all'involucro

Il banco misura separatamente il contesto Rust, il testo prodotto dall'adapter Codex di laboratorio e la riga serializzata da consegnare al trasporto. Misurare solo il contesto non basta: due candidati di 3.684 e 3.683 byte sono diventati rispettivamente 13.155 e 4.394 byte nella riga finale, per via delle diverse sequenze di escape. Le dodici misure Rust (tre per ciascuna delle quattro fixture) coincidono esattamente con la serializzazione eseguita da Node e dall'attuale costruttore di frame del banco.

Se non entra il pacchetto obbligatorio, non viene prodotta nessuna anteprima. I candidati facoltativi che sforano vengono omessi interi, senza tagliare frasi e senza bloccare un candidato più piccolo dopo. La fonte di un'altra pratica e la bozza restano escluse.

Tre nuovi gruppi Rust, quattro regressioni Rust, i due oracoli del formato e tre regressioni Node precedenti: tutto offline. I cap 4.096 per il contesto e 8.192 per il messaggio sono del banco esistente, non di un servizio. Il cap di 8.192 sulla riga è un vincolo ulteriore della fixture; nessuna affermazione su token, limiti commerciali o traffico live. Il calcolo è legato ai metadati fissi del collaudo; non è un codec generico e non cambia l'adapter reale. Nessuna chiamata a provider.

Riprodurre: <code>bash discovery/v2/qualification/harness-matching/qualify_context_wire.sh /percorso/rustc /percorso/node</code>.
