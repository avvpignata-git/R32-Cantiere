# R33/T16 | Verifica indipendente delle fonti: la selezione comune nasconde un'omissione

Tre controlli sintetici con il medesimo passaggio Analyst → Validator. Una ricevuta indica la consegna l'11 marzo; un registro dello stesso fascicolo fittizio dice che non risulta. Il caso non stabilisce il valore probatorio dei documenti.

| Materiale letto dal verificatore | Esito |
|---|---|
| Solo la selezione dell'analista, che contiene la ricevuta | La citazione è esatta e il banco non rileva conflitti. |
| Inventario indipendente con entrambi i documenti, senza cambiare l'elaborato | Il banco respinge per fonte pertinente omessa. |
| Inventario e consegna entrambi completi | La data resta controversa e il conflitto è visibile. |

**Riuso.** Il passaggio di consegne è l'oggetto da verificare, non la fonte dell'inventario. Separare inventario, risoluzione delle citazioni e riferimenti metodologici. Il controllo di T16 verifica completezza soltanto rispetto all'inventario ricevuto; non ne prova la completezza effettiva. In T17 [il comparatore](https://github.com/avvpignata-git/R32-Cantiere/blob/bba63d6b1dd0419547d825cffe2f98ffcdca21bf/harness-g0/inventory_comparison.py) distingue assente da versione ignota e conta anche le differenze oltre la vista troncata, ma non stabilisce affidabilità, contenuto o rilevanza; [il banco di navigazione](https://github.com/avvpignata-git/R32-Cantiere/blob/bba63d6b1dd0419547d825cffe2f98ffcdca21bf/harness-g0/test_context_navigation.py) legge selettivamente, non qualifica un inventario indipendente. Non occorre caricare ogni fonte nel prompt: il verificatore deve poter consultare l'inventario completo della pratica e leggere da sé le fonti pertinenti, inclusa quella contraria.

**Riproduzione.** Con Node 24.24.0, da checkout T16, copiare il test e i due sorgenti intatti in una directory temporanea, poi eseguire in isolamento:
```sh
dir="$(mktemp -d)"
cp discovery/evidence/2026-12-13/independent-sources/independent_inventory.test.mjs "$dir/"
cp discovery/v2/qualification/docx-source/{evidence_handoff_lab,citation_quality}.mjs "$dir/"
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 "$(command -v node)" --test "$dir/independent_inventory.test.mjs"
```
Sorgenti T16: blob `14d7c4d24d0d0787e95df5ab81969f1067b69775` e `89215072ab877740d6a392bcc05945fc5090128b`. Tre controlli passati. Due funzioni nello stesso processo, tipi e date assegnati dal banco; non dimostra indipendenza tra modelli, completezza del corpus reale o correttezza giuridica. Nessun test A–F, nessun accesso a Notebook, dato reale, provider o rust core modificato.
