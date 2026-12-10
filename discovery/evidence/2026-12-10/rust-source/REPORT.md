# R33 · Intervalli delle citazioni UTF-8 in Rust

**Esito:** 1.160 verifiche differenziali su 13 documenti sintetici, con 233 intervalli accettati e 927 rifiutati, tutti concordi con l'oracolo Python. Il binario passa 14 gruppi, uno per documento più la prima prova italiana. Rust 1.100.1, Linux x86_64 in namespace di rete isolato, nessun crate esterno.

La primitiva `checked_passage` restituisce una vista presa in prestito dei soli byte richiesti. Rifiuta un documento UTF-8 non valido anche quando l'errore è fuori dall'estratto; rifiuta mezzi caratteri multibyte, intervalli nulli, invertiti o fuori dal documento. Tenuta la stessa soglia del riferimento: snapshot di massimo 65.536 byte, estratto di massimo 4.096 byte. Coperti testo accentato, caratteri combinanti, emoji, ideogrammi, BOM, NUL, CRLF e byte invalidi. Nessuna normalizzazione: un indice di byte non è una posizione grafica né una coordinata PDF/OCR.

Il confronto riguarda la sola estrazione. L'oracolo Python riceve il digest corretto della fixture per non confondere l'esito con quello sull'identità della fonte. Rust in questa prova non calcola digest, non verifica autenticità e non concede permessi. Integrato ma ancora sperimentale, il primo test successivo collega la selezione delle bozze e l'estratto: il modello non sceglie la bozza, e un riferimento esclusivo di B restituisce nulla in A e solo il passaggio previsto dopo il cambio locale a B. I record del test sono sintetici già fidati; la verifica indipendente del contenuto e gli altri rifiuti restano da integrare. Nessuna modifica a Frame, T17 o main.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`, in un ambiente isolato:

```sh
tmp=$(mktemp -d)
python3 -B differential_source_slice.py "$tmp/generated.rs"
rustc --edition=2021 --test "$tmp/generated.rs" -o "$tmp/slice-test"
"$tmp/slice-test" --test-threads=1
```
