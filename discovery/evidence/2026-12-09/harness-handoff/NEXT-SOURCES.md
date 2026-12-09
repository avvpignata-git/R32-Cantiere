# Successivo: qualificare REA e Craft Anything come strumenti del cantiere

Recuperati i due repository pubblici ai pin già qualificati, senza eseguirli.

- Craft Anything `214a5491f50eb2a5af3cb026bff88ed71fb0d979`: il README documenta funzioni CLI utilizzabili senza IA per l'ispezione; `crates/analysis/src/js_compare.rs` e `crates/analysis/tests/compare_vendor_versions.rs` sono il primo punto da leggere per un confronto limitato fra due varianti di sorgente. Licenza di progetto duale MIT/Apache-2.0; verificare separatamente dipendenze/NOTICE per il sottoinsieme effettivo.
- REA `3c32c85c816da6833be62abdc0978d4b04b92879`: `src/application/artifacts/ArtifactComparisonEvidence.ts` e il test omonimo sono il primo punto da leggere per una prova differenziale passiva e locale. Verificare che il percorso non invochi engine generici o strumenti host e che la licenza del sottoinsieme sia verificata.
- Primo candidato di R33: isolare la proiezione che conserva una decisione locale quando cambia formato/adapter, confrontando due piccole implementazioni sintetiche create dal Cantiere e usando il risultato come supporto al collaudo, non come ingresso del prodotto. Solo analisi statica di pubblico/sintetico; niente binari di terzi, accessi o esecuzione dei server generici. Questi sono percorsi candidati, non moduli promossi o strumenti già eseguiti.
