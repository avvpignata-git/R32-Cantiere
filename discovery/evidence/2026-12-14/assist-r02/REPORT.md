# R33 | R02: quattro ingressi identici, esecutore senza attesa

Nel [caso assegnato R02](https://github.com/avvpignata-git/R32-Cantiere/blob/2c908e34bc18e0cedf138557bb4b02bf570e981b/discovery/evidence/r33-assistenza/input/casi.json), la richiesta permette di correggere la sola motivazione e protegge le conclusioni. L'esecutore, Case Assistant, Skill Assistant e Compliance Sentinel hanno ricevuto ciascuno gli stessi 88 byte, con la stessa impronta. Quattro caselle separate e quattro avvii osservati; nessun ruolo riceve l'uscita di un altro. Lo Skill Assistant è trattenuto da un evento controllato; l'esecutore ha consegnato la proposta prima del suo rilascio, senza scrivere l'atto. La correzione compare nella motivazione; le conclusioni coincidono byte per byte con l'originale della fixture.

| Interazioni ripetute R02 | Avvii simulati | Conclusioni integre | Mediana locale |
|---:|---:|---:|---:|
| 100 | 400 | 100/100 | 42,2 µs |
| 200 | 800 | 200/200 | 41,6 µs |
| 500 | 2.000 | 500/500 | 41,5 µs |

**Riproduzione:** `bash reproduce.sh /percorso/checkout-R32-Cantiere` (Python 3.12.16, Linux, namespace senza rete; il checkout deve avere l'oggetto Git `2c908e34bc18e0cedf138557bb4b02bf570e981b`). Input già esistenti: `casi.json` blob `835457d8055cc62498c568a1db9954052c2d5367` e `ruoli.json` blob `07c2d02cc501b0297fc6df076314ea0ffda6fea2`. Il runner non estrae né legge il percorso del giudice. Conservati traccia del caso e conteggi; istanti e durate non sono risultati ripetibili al nanosecondo.

**Limiti:** una simulazione deterministica in un singolo processo, con funzioni distinte nella stessa implementazione. Proposta e chiusura contenute nella fixture sono un controllo locale, non un giudizio indipendente. I lotti ripetono lo stesso R02, non 800 casi distinti. Non misurano qualità, utilità, omissioni professionali, falsi allarmi, costi, token o latenza di modelli veri. Non sono state inviate richieste, modificati file d'atto o provati Rune, Hermes o modelli. Nessun effetto esterno. **Prossimo punto:** R05 sul medesimo incarico dopo il cambio simulato di esecutore, con revisione e prescrizione vigenti, senza promuovere la vecchia revisione.
