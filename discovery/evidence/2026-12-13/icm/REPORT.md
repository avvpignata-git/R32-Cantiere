# ICM Architect · Mappa navigabile, non attestazione delle fonti

Sorgente: [RinDig/icm-architect, commit 8bc2f56](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c), MIT (blob licenza `11070c9a9e28eb3d92e7ba940b563e6a2e63658c`). Le due utility esaminate usano la sola libreria standard Python. Nessuna acquisizione o dipendenza introdotta.

| Componente | Evidenza riprodotta | Uso e residuo |
|---|---|---|
| `scripts/index.py`, blob `ac77eb9ef3285f2ece1d030bf77aa9e6e1db328c` | L'indice ripetuto a parità di note è identico, la fonte resta intatta, il titolo leggibile rimanda al percorso relativo con spazi codificati. | La generazione di mappe è una funzione circoscritta a basso residuo se gli input sono già versionati; non è il catalogo autorevole delle fonti, né un database di pratica. |
| `scripts/links.py`, blob `2f363aedbdcd652349ce9b83045e0f8521262c7c` | Documento mancante distinto da documento esistente; il grafo punta al file. Un titolo di destinazione scomparso o una fonte sostituita allo stesso percorso non fanno fallire il controllo. Una dipendenza futura può essere ammessa; quella marcata `reference` deve esistere. La sezione localizzata della prova non viene controllata come `Inputs`. | Utile come controllo editoriale. Per attestazione occorrono identificativi, versione/digest e ancore già qualificate in R33. Non riutilizzare il parser minimale come validatore completo: per i contratti bilingui usare campi espliciti, indipendenti dall'intestazione. |

**Rapporto con FreeHand.** C mette a disposizione una mappa prevedibile per trovare le fonti; F lascia allo specialista decidere cosa chiedere e conservare. Sono scelte diverse e compatibili con le stesse fonti canoniche e lo stesso strumento mediato di lettura. Non sono prova che C o F siano più completi o economici. Criteri e abbinamenti restano alla Direzione Cantiere. Non assumere l'agente unico o un tetto ICM di 8.000 token come requisiti.

**Riproduzione:** a partire dai due blob verificati, `python3 -IB verify.py /directory/che/contiene/links.py-e-index.py -v`. Otto controlli su fixture inventate in directory temporanee, nessun accesso a servizi, modello o dato reale. I controlli negativi mostrano i limiti semantici, non errori di un modello. Il lavoro residuo non è quantificato in ore o costi.
