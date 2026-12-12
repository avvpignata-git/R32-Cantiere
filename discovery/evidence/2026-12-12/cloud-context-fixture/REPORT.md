# R33/T16 — Preparazione offline del primo collaudo Cloud con contesto

Il primo eventuale invio deve verificare qualcosa di più di un codice ripetuto a memoria: la risposta si compone di progetto, revisione dell'incarico e testo della questione. Il risultato completo non compare nel messaggio. Il pacchetto contiene solo dati fittizi, generati dal proiettore Rust esistente; nessun documento o strumento richiesto. Questa prova non dimostra l'uso dei sette livelli nel ragionamento né il passaggio a un secondo modello.

Sei casi passati in un namespace senza rete, sorgenti Rust da archivio pulito del commit `9e79e96071104e549d7d0b29d9c9f8b0b6c47ae5`: risposta composta; modifica della questione a revisione invariata; alienità di ambito; revisione scaduta; ritorno da identificativo o percorso fittizio diverso; risposta incompleta, con azioni o testo aggiuntivo. Il comparatore accetta soltanto un eventuale singolo LF finale oltre al testo esatto.

Il ritorno e tutti i suoi metadati sono costruiti dal test; questi controlli non autenticano un servizio né provano disponibilità, quota, costo o tracciabilità live. Nessun prompt inviato, nessun servizio contattato durante il collaudo, nessun impegno di spesa. Non è stato aggiunto un percorso di invio. Prima di un eventuale invio servono verifica attuale di quota e assenza di extra, e consenso specifico.

## Riproduzione

Dalla radice del repository con Rust 1.100.1, Python 3 e una directory temporanea scrivibile, eseguire in isolamento:

```sh
p=discovery/evidence/2026-12-12/cloud-context-fixture
tmp=$(mktemp -d)
rustc --edition=2024 discovery/v2/qualification/harness-matching/context_wire.rs -o "$tmp/fixture"
"$tmp/fixture" > "$tmp/projected.jsonl"
python3 -B "$p/prepare_context_answer.py" "$tmp/projected.jsonl"
python3 -B "$p/test_fixture.py" "$tmp/projected.jsonl"
```
