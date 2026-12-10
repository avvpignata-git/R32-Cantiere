# R33 T16 — Controlli prima di inviare il contesto al modello

**Esito:** su una pratica sintetica, due adattatori simulati ricevono lo stesso pacchetto preparato da R33. Ci sono i sette livelli, la decisione già approvata, la revisione della procedura e il prossimo passo. Non ci sono le fonti escluse né la diagnostica interna.

- Prima di leggere il catalogo locale, il prototipo confronta pratica, revisione e numero della selezione di bozza. Una selezione vecchia resta non valida anche tornando alla bozza originaria.
- La proiezione T16 ammette le fonti della bozza attiva e dei suoi antenati, se approvate e verificabili sulla copia corrente. Se una fonte è esclusa, il modello non vede il suo identificativo o testo. Un cambiamento delle fonti non viene confuso con un cambiamento di decisione.
- Budget insufficiente anche di un byte: nessuna invocazione dello stub. Al limite esatto dei contenuti obbligatori si possono omettere i soli materiali facoltativi. Le omissioni e l'impronta della vista sono restituite al chiamante locale, non allo stub.
- Sette nuovi gruppi di test, più venti regressioni della proiezione, dei limiti e della ricezione. Python 3.12.16 e Linux x86_64 in namespace di rete separato, fixture in memoria, nessuna dipendenza esterna.

Il pacchetto contiene la proiezione effettiva del prototipo T16; non incorpora né sostituisce il demo T17. Il chiamante del prototipo fornisce uno snapshot fidato e coerente. Non è stato provato l'aggancio a uno store transazionale, il caso di aggiornamenti simultanei, l'autenticazione del chiamante, una policy di produzione, il Frame o un provider effettivo. Il limite è in byte UTF-8 del pacchetto, non in token o costi di un provider. La ricevuta del finto adapter non è un'autorizzazione.

Prossimo lotto separato: confronto di due pareri specialistici sulla stessa versione di un incarico. Il primo test conserva un parere favorevole e uno contrario, senza generare un'approvazione.

## Riproduzione

Dalla cartella di qualificazione:

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_resume_dispatch test_branch_sources test_context_budget test_replay_demo
