# R33/C1 | Una risorsa Company Brain, due proiezioni riproducibili

La risorsa inventata `source/resource.json` definisce una sola volta identità, prescrizione, procedura, revisione e impronta del registro necessario. Non dichiara un modello. Cinque gruppi di controllo offline: riproducibilità in entrambi i formati, conservazione letterale, dipendenza assente o mutata, rifiuto della r1 al passaggio alla r2 e rilevamento della perdita della negazione o della ricevuta di dipendenza.

| Destinazione | Esito osservato | Non verificato |
|---|---|---|
| Agent Skills, candidato Codex | `SKILL.md` con nome, descrizione, prescrizione e riferimento relativo. Dipendenza inclusa e verificata per byte. | Installazione, scoperta, selezione o esecuzione nel client. |
| Workspace Studio | Testo inglese e ricevuta esterna con la stessa prescrizione e dipendenza. Il collegamento Drive resta volutamente da associare; la ricevuta dice “non pronto”. | Accesso nel tenant, capacità di associare il file in isolamento, conservazione della versione in Studio o risposta del modello. |

Riferimenti di superficie: [Agent Skills](https://agentskills.io/specification), [Workspace Studio e collegamenti Drive](https://support.google.com/workspace-studio/answer/17307546?hl=en). La ricevuta è del banco, non una conferma del fornitore e non attesta che un modello legga la fonte. La verifica confronta l'uscita prodotta con una rigenerazione a partire dalla risorsa corrente; non valida una copia in un client reale. Nessuna risorsa professionale, installazione, importazione o chiamata. C1 Company Brain è distinto dalla prima prova Notebook omonima.

Da questa directory in Linux:
```sh
unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C.UTF-8 python3 -B verify.py source -v
example="$(mktemp -d)"
python3 -IB project.py source 2 agent-skills "$example/agent-skills"
python3 -IB project.py source 2 studio "$example/studio"
```
Python 3.12.16; sola libreria standard. **Da chiarire:** quale strumento esistente può evitare trasformazioni duplicate; nessun formato, adattatore o runtime acquisito. Il vincolo di apertura della fonte dal pannello Rune resta distinto.
