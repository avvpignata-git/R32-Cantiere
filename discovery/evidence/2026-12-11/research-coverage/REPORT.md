# T16 – Quando la ricerca perde una fonte contraria

11 dicembre 2026. Due quesiti fittizi, 12 brevi documenti sintetici, sette
documenti pertinenti etichettati a mano nella fixture. Le etichette sono
separate dalle query e non vengono passate al motore. Confronto tra una parola
e una disgiunzione di tre termini sull'intero campione in SQLite FTS5, sia
senza limite sia con tetti di 2 e 4 risultati; parità di ranking risolta per ID.

Senza limite la ricerca letterale trova 2 pertinenti su 7 con 2 falsi positivi.
La ricerca estesa ne trova 6 su 7 con 4 falsi positivi. Rimane esclusa una
fonte contraria che racconta con altre parole il mancato ricevimento. Per il
quesito sulla decorrenza, una seconda fonte contraria compare nella lista
estesa completa, ma sparisce anche limitandola ai primi quattro risultati.
Nel campione, trovare l'espressione negata non significa che il motore
abbia capito la negazione. Il rango non è un parere.

Indicazione sperimentale: quando i risultati sono troncati, mostrarlo
esplicitamente; esaminare le fonti candidate prima di attribuire loro valore, senza
presentare l'assenza di contrari come conclusione. I tassi sono quelli del
solo campione costruito per mostrare questi limiti, non stime per uno studio.
Nessuna adozione di SQLite: solo fonti fittizie, schema
temporaneo in memoria, niente provider, rete, Frame o contenuti di pratiche.

## Riproduzione

Dalla directory `discovery/v2/qualification/harness-matching`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B research_coverage.py
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v \
   test_research_coverage test_research_brief test_correction_rehearsal \
   test_specialist_review test_branch_sources test_research_screening
```

Quattro nuovi test differenziali, 25 prove preesistenti e una prima prova del
lotto successivo. Quest'ultima collega la classificazione locale alla scheda:
un risultato ancora da esaminare non diventa né favorevole né contrario.
Il filtro iniziale non è ancora legato a un identificatore di lotto, revisioni
di ricerca o indicazione di troncamento; questi sono i confini da provare nel
passo seguente. Prove manuali nel cloud a rete isolata, non GitHub Actions.
