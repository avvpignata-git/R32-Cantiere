# R33 | R02: quattro ingressi identici, esecutore senza attesa

Nel [caso assegnato R02](https://github.com/avvpignata-git/R32-Cantiere/blob/2c908e34bc18e0cedf138557bb4b02bf570e981b/discovery/evidence/r33-assistenza/input/casi.json), la richiesta permette di correggere la sola motivazione e protegge le conclusioni. L'esecutore, Case Assistant, Skill Assistant e Compliance Sentinel hanno ricevuto ciascuno gli stessi 88 byte, con la stessa impronta. Quattro caselle separate e quattro avvii osservati; nessun ruolo riceve l'uscita di un altro. Lo Skill Assistant è trattenuto da un evento controllato; l'esecutore ha consegnato la proposta prima del suo rilascio, senza scrivere l'atto. La correzione compare nella motivazione; le conclusioni coincidono byte per byte con l'originale della fixture.

| Interazioni ripetute R02 | Avvii simulati | Conclusioni integre | Mediana locale |
|---:|---:|---:|---:|
| 100 | 400 | 100/100 | 42,2 µs |
| 200 | 800 | 200/200 | 41,6 µs |
| 500 | 2.000 | 500/500 | 41,5 µs |

**Riproduzione:** `bash reproduce.sh /percorso/checkout-R32-Cantiere` (Python 3.12.16, Linux, namespace senza rete; il checkout deve avere l'oggetto Git `2c908e34bc18e0cedf138557bb4b02bf570e981b`). Input già esistenti: `casi.json` blob `835457d8055cc62498c568a1db9954052c2d5367` e `ruoli.json` blob `07c2d02cc501b0297fc6df076314ea0ffda6fea2`. Il runner non estrae né legge il percorso del giudice. Conservati traccia del caso e conteggi; istanti e durate non sono risultati ripetibili al nanosecondo.

**Limiti:** una simulazione deterministica in un singolo processo, con funzioni distinte nella stessa implementazione. Proposta e chiusura contenute nella fixture sono un controllo locale, non un giudizio indipendente. I lotti ripetono lo stesso R02, non 800 casi distinti. Non misurano qualità, utilità, omissioni professionali, falsi allarmi, costi, token o latenza di modelli veri. Non sono state inviate richieste, modificati file d'atto o provati Rune, Hermes o modelli. Nessun effetto esterno. 

## R05: ripresa e nuova prescrizione

Dallo stesso checkpoint SQLite, un secondo processo e una seconda identità simulata riprendono il medesimo incarico alla revisione 2. La motivazione proposta in R02 resta intatta. R05 permette una **nuova proposta** anche sulle conclusioni; il testo originale non viene modificato. La risposta di un assistente relativa alla revisione 1 non passa. Anche una richiesta di altra pratica o dal precedente esecutore è respinta. Due richieste identiche del nuovo esecutore registrano una sola proposta nel database temporaneo.

`bash reproduce_r05.sh /percorso/checkout-R32-Cantiere` riproduce sette comandi in sette processi Python 3.12.16 sullo stesso SQLite 3.53.1, in isolamento di rete. Il pin dell'input è quello R02, nessun accesso al percorso del giudice. Il checkpoint R02 è ricostruito deterministicamente dall'input: non è una sessione importata da Rune o da un modello. Il blocco del duplicato è per una **riga locale**, solo sulla revisione ammessa e nella stessa transazione; non prova unicità di PEC, servizi o chiamate esterne, né un sistema di autenticazione.

**Prossimo punto:** allineare la pendenza Rune allo stato portabile e verificare il riferimento ArtCraft nel simulatore. In parallelo, prima proiezione rigenerabile della stessa risorsa Company Brain in due formati, con prescrizione e dipendenze mantenute.
