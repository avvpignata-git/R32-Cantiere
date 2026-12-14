# C1 · Sottrazione di funzioni Company Brain

**Risultato discriminante.** Nell'unica risorsa sintetica C1, il
validatore originale di Infinite Brain OS ha accettato sia «Do not
present an unverified delivery as established.» sia il testo con «not»
rimosso. Ha invece respinto l'assenza del metadato `export_class`. Il
comportamento osservato separa controllo di struttura e fedeltà della
prescrizione. Il controllo R33 già esistente, una volta rigenerato
l'artefatto dalla fonte autorevole, ha respinto la stessa perdita di
negazione in entrambe le destinazioni. Non è una vulnerabilità di per sé:
questi controlli rispondono a domande diverse.

## Prove e decisioni da sottoporre al Cantiere

| Donatore e revisione osservata | Che cosa resta se lo si sottrae | Proposta |
|---|---|---|
| [OKF 0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/dfef2d1572aba0f9a1b7d305f6cf02836b62cce1/SPEC.md) | La generazione locale resta 2/2. Un solo estratto inventato è esportato e reimportato letteralmente; senza digest l'importatore R33 non lo lega alla dipendenza; rifiuta anche un corpo mutato. | Scambio di conoscenza derivata. La regola obbligatoria non finisce nel bundle OKF. Il digest è un'estensione R33, non un obbligo OKF. Apache 2.0, `LICENSE.md` blob `6b0b1270`. |
| [ICM Architect](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) | Nel controllo deterministico senza scansione, raggiungibile 1/1 con mappa, 0/1 da un ingresso vuoto, 1/1 con ID già noto. La mappa si rigenera senza una seconda copia manuale e non contiene prescrizioni. | Mantenere l'orientamento generato, non adottare un altro registro canonico né far dipendere la regola obbligatoria dalla scoperta. MIT, `LICENSE` blob `11070c9a`. |
| [Infinite Brain OS](https://github.com/starmynd-org/infinite-brain-os/blob/c8f61e5499b31ee814ab0466a7a66951f318ab0b/_system/validate.sh) e [Harness](https://github.com/starmynd-org/infinite-brain-harness/blob/542b0b1402ba2a1ad75283fa570a91d50ea2be19/README.md) | Controllo originale di struttura passato con negazione invertita, non con chiave mancante. L'esperimento R33 funziona con un solo deposito, non rende conto dei casi multi-brain né misura il valore di ritiri Git. | Valutare singole convenzioni di schema; non sostituire i controlli R33 o aggiungere mount, push o router paralleli per questo caso. Stesso MIT blob `ea130eae` per entrambi. |
| [Maestro 1.6.4](https://github.com/josstei/maestro-orchestrate/blob/285aede9ab76d5e237d7ea7ac04629ca8a1099fe/scripts/generate.js) | Due proiezioni r1 non sono accettabili dopo r2 (2/2 respinte). Il proiettore R33 già presente rigenera entrambe (2/2 integre) da un'unica risorsa r2. | Conservare il principio dei generatori per destinazione, non installare un secondo generatore per questi due formati né importare l'organico. Maestro ispezionato, non eseguito. Apache 2.0, blob `261eeb9e`. |

Non sono licenze di dipendenze chiuse per distribuzione. Nessun codice
del donatore inserito nel repository. Non si inferisce perdita zero su
fonti reali, navigazione autonoma del modello, interoperabilità con un
lettore OKF generalista, equivalenza fra gli harness o import Workspace.
Lo Studio nel banco C1 resta non pronto: il riferimento Drive non è
associato. Per la parte ICM, il controllo dei percorsi recupera una
convenzione; non ripete la prova delle citazioni o il collaudo A–F.

## Riproduzione

Dalla directory `discovery/evidence/2026-12-14/brain-adapters`:

```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -B donor-ablation/compare.py
bash donor-ablation/validate_donor.sh /tmp/infinite-brain-validate.sh
```

Per il secondo comando fornire il file `_system/validate.sh` al commit
collegato sopra, blob Git `e0fac1e1e66e800b01661f7890732e179a175750`,
SHA-256 `1f5181c22b4b7aeb5b9d360d114d3cbc009926974ae8752d5163ab0771d3a152`.
L'esecutore controlla l'hash prima di lanciare il file in un albero
temporaneo e senza rete; non sono presenti gli ulteriori hook del
progetto. Esiti 0/0/1 per baseline, negazione invertita, chiave rimossa.
Confronto R33 in tre gruppi Python 3.12.16, nessuna dipendenza aggiunta.
La proiezione OKF è un sottoinsieme del profilo scelto (scalari JSON
come YAML 1.2), non un validatore YAML/OKF completo. Le revisioni,
le misure binarie e il file originale permettono un controllo separato
da parte del Cantiere.
