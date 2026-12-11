# R33 · Testi esatti nel passaggio del contesto

Il proiettore Rust dei sette livelli ora ha un formato sperimentale strutturato, non legato al provider. L'oracolo Python ha riletto parola per parola i sette livelli e l'unica fonte della pratica ammessa; Node ha verificato la lettura indipendente. Virgolette, a capo, tabulazioni, barre inverse, segni non latini, caratteri combinati e delimitatori letterali restano invariati dopo la lettura. Una stringa che somiglia a campi JSON non diventa un nuovo campo; nessuna affermazione sul modo in cui un modello interpreti quel testo.

Il budget vale per i byte effettivamente serializzati. A un byte sotto la soglia obbligatoria non risulta alcun pacchetto; alla soglia il contenuto obbligatorio è integro; col budget adeguato entra l'estratto consentito. Fonte estranea e fonte in bozza non entrano in nessuna delle prove.

Tre gruppi Rust, una regressione Rust, confronto con due decodificatori indipendenti (32 caratteri di controllo, pacchetto di esempio di 789 byte) e tre regressioni Node del precedente banco Codex: tutti offline. Nessun nuovo parser, crate o formato imposto alla produzione; scrittore limitato a schema fisso, basato sulle regole per le stringhe UTF-8 di [RFC 8259 §7–8](https://www.rfc-editor.org/rfc/rfc8259#section-7). Nessuna chiamata a provider e nessun dato reale. Questo budget non è ancora la misura completa della richiesta di un adapter né un conteggio token.

Riprodurre: <code>bash discovery/v2/qualification/harness-matching/qualify_context_wire.sh /percorso/rustc /percorso/node</code>.
