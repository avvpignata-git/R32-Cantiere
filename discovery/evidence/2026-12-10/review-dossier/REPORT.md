# R33 T16 — Un’unica scheda di revisione per una pratica fittizia

L'esperimento unisce i passi già collaudati: una scheda sola presenta la citazione prima e dopo le revisioni di un file di prova, gli estratti verificati, i pareri distinti e le decisioni già vigenti. La bozza resta esplicitamente non approvata.

- La scheda è costruita usando un solo stato locale, un incarico con revisione e un documento identificato da impronta. Non accosta pareri di altre pratiche, bozze o revisioni dell'incarico. Se cambia il file non riusa la scheda precedente anche quando il testo selezionato sembra uguale.
- La fonte deve essere trattata da almeno uno dei due pareri e verificabile nel ramo corrente. Il controllo mette le due versioni a confronto con lo stesso passaggio e non ritorna una scheda parziale se una fonte è superata.
- Sei gruppi nuovi e 26 regressioni. Python 3.12.16, Linux x86_64 in namespace di rete separato. Tutti i dati e i pareri sono fixture, non generati da un modello.

Non è un sistema di approvazione, non esegue scritture, non autentica i revisori, non è uno store transazionale e non impiega documenti o provider reali. Lo stesso file è letto nelle due viste, non modificato. La prova sugli abbonamenti resta separata.

Il lotto seguente è già avviato: primo controllo di una risposta umana simulata «rimanda in correzione», che vale per la scheda esatta che il revisore ha visto e non per il testo cambiato. Nessuna risposta è stata richiesta a un revisore reale.

## Riproduzione

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_review_dossier_demo test_docx_package_probe test_docx_quote_probe test_citation_wording test_specialist_review
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B review_dossier_demo.py
