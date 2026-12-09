# R33 | Ricomposizione dell'harness: non indovinare quale decisione riprendere

## Funzione esaminata
Quando due elementi si somigliano, il passaggio a un altro adapter non deve riattribuire una decisione sulla base dell'ordine in cui compaiono. Ho confrontato due primitive pubbliche eseguendole solo su input sintetici, senza attivare i motori generali di REA e Craft Anything.

| Campione | REA, matcher versioni | Craft Anything, singolo passaggio |
|---|---|---|
| Un solo candidato con chiave uguale | Lo abbina | Lo abbina |
| Due candidati con la stessa chiave, senza prova ulteriore | Lascia entrambi come candidati, nessun abbinamento | Prende il primo disponibile |
| Stessi due candidati, ordine invertito | Stesso risultato non risolto | Cambia il candidato preso |
| Nessuna chiave uguale | Nessun abbinamento | Nessun abbinamento |
| Criterio successivo di identità esatta | Il matcher REA può risolvere il caso | Non esaminato: il test Craft è di una sola primitiva, non dei passaggi complessivi |

L'esito Craft è coerente con lo scopo documentato di quel singolo passaggio: non è un difetto accertato nel confronto completo. Per l'identità di progetto e delle decisioni R33, proporrei il principio sperimentato in REA: dichiarare l'ambiguità, non assegnare d'ufficio. Per R33 userei soltanto l'identità locale esatta come prova positiva; il fatto che due contenuti si somiglino non basta.

## Riproduzione e provenienza
- [REA](https://github.com/morluto/rea/blob/3c32c85c816da6833be62abdc0978d4b04b92879/src/domain/javascript/javascriptApplicationVersionKeys.ts): `matchJavaScriptApplicationVersions`, sorgente non modificato, Node 24.22.3. MIT per il progetto a questo pin; solo otto sorgenti upstream e moduli standard Node nel percorso eseguito. Nessun npm install o server.
- [Craft Anything](https://github.com/storytold/craft-anything/blob/214a5491f50eb2a5af3cb026bff88ed71fb0d979/crates/analysis/src/js_compare.rs): `claim_pass`, funzione non modificata, Rust 1.100.1, libreria standard. Licenze MIT/Apache-2.0 del progetto. Il file di prova è ricostruito dal pin; nessun sorgente upstream distribuito nel nostro deposito.
- Dagli oggetti Git già recuperati ai due pin, lanciare `sh stage-fixtures.sh /checkout/rea /checkout/craft` nella cartella delle prove. Eseguire `node --experimental-transform-types test-rea.mjs`, poi `rustc --edition=2024 -o craft-probe craft-test.rs` e `./craft-probe`. Le fasi di esecuzione sono state ripetute con rete isolata: stessi risultati. Non eseguire un installer o il runner generale degli strumenti per riprodurre questo confronto.
- Non sono stati coinvolti codice proprietario, programmi bersaglio, account o dati di studio; nessuna decisione di acquisizione. Il confronto non è un benchmark prestazionale né una verifica di tutto REA/Craft.

## Prossimo lavoro già avviato
Primo criterio d'identità scritto dal Cantiere in `identity_boundary.py`, senza riprendere codice upstream: solo un ID locale presente una volta per lato può proseguire; il duplicato e l'ID mancante si distinguono. Tre test iniziali passati. Il prossimo passaggio è collegarlo alla prova di cambio adapter e verificare che una ripresa ambigua lasci intatte le decisioni già registrate. Nessun cambiamento al Frame.
