# T16 – Prova di lettura progressiva del contesto

11 dicembre 2026. Due quesiti fittizi, 12 fonti sintetiche, stesso selettore,
stessa regola stabile e stessi byte restituiti al termine. Dal catalogo di
ingresso si apre la raccolta del quesito e poi soltanto i documenti indicati.
Il confronto carica invece tutti i documenti prima di scegliere gli stessi
pertinenti. Il conteggio misura file e byte letti dal programma sul filesystem
temporaneo generato dal test, non letture su disco fisico, token, tempo del
modello o prestazioni in produzione.

| Quesito | Dal catalogo | Caricamento integrale |
| --- | ---: | ---: |
| Decorrenza | 7 file, 363 byte | 15 file, 784 byte |
| Integrità | 6 file, 315 byte | 15 file, 770 byte |

I riscontri coincidono con gli attesi della fixture in entrambe le prove.
L'indice già conosce questi collegamenti: non scopre autonomamente i
documenti. Per decorrenza include il riscontro formulato in altre parole
che la ricerca lessicale estesa non aveva trovato. Se il file nominato
manca, il percorso si ferma; se l'indice omette del tutto il riferimento,
non rileva da solo quella lacuna. L'indice integra la ricerca, non la
sostituisce e non certifica la copertura.

T17 al commit `00392a946bc796a3081db891b5837852ba69b78e` ha verificato
il controllore dei link di ICM. Prova separata T16: un lettore originale
strumentato apre materiali effettivi e conta i byte sul medesimo compito.
Non sono stati rieseguiti né adottati script ICM. Né catalogo né testi
sono istruzioni eseguibili. Niente modello, pratica reale, gestione di
autorizzazioni, storia delle decisioni o implementazione del Frame.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B context_walk.py
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v \
   test_context_walk test_research_walkthrough test_research_screening test_research_coverage \
   test_research_brief test_correction_rehearsal test_specialist_review test_branch_sources \
   test_source_to_paragraph
```

5 gruppi sul percorso, 40 regressioni e prima prova del raccordo a un
paragrafo (46 totali). Prove manuali a rete isolata, non GitHub Actions.
Nel primo raccordo un frammento di bozza riporta fedelmente la locuzione
contraria recuperata dal catalogo; da verificare ancora ambito, riferimenti
puntuali e distinzione fra testo di fonte e inferenza proposta.
