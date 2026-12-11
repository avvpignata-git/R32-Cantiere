# T16 – Dai risultati della ricerca alla scheda

11 dicembre 2026. Prototipo in memoria su testi fittizi, in sola lettura.

La scheda distingue riscontri favorevoli e contrari, risultati non pertinenti
con il motivo dello scarto e risultati che il motore aveva trovato ma non ha
mostrato. Se resta un candidato da esaminare, non produce la scheda finale.
Il numero dei risultati non mostrati si riferisce alla lista prodotta dalla
ricerca, non ai documenti che la ricerca non ha trovato.

La classificazione vale per la lista esatta: modificare quesito, incarico,
bozza, revisione, risultati visibili, conteggio dei tagli o contenuto delle
fonti richiede una nuova lettura. Un'ancora estranea o non più verificabile
non esce dalla funzione. Se non entra nel limite di byte, la scheda
non nasconde scarti, tagli o riscontri contrari per far posto al resto.

Le classificazioni sono input della prova; la ricerca non assegna loro valore
probatorio. Nessun sistema di autorizzazioni, storicizzazione delle decisioni,
firma, archivio, provider o dato reale. Nessuna adozione di componenti. L'ID
della vista è un controllo di coerenza dei dati correnti, non autenticazione.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v \
   test_research_screening test_research_coverage test_research_brief \
   test_correction_rehearsal test_specialist_review test_branch_sources test_research_walkthrough
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B research_screening_example.py
```

Sette gruppi sulla scheda di esame, 29 gruppi di regressione e la prima
prova del percorso unitario (37 totali). Prova manuale nel cloud a rete
isolata, non GitHub Actions. Il primo percorso esegue davvero la ricerca
fittizia e alimenta la scheda: anche con zero tagli della lista, la
controprova formulata diversamente rimane fuori e la verifica resta aperta.
