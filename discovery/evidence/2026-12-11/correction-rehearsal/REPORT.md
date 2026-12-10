# R33 T16 — Una bozza corretta rientra in revisione

Collaudo locale su un caso fittizio, dall'osservazione del revisore alla nuova scheda. La prima versione contiene una citazione difforme e viene rimandata in correzione. La seconda versione è un documento fornito separatamente nella simulazione: non è una riscrittura automatica. Il prototipo verifica nuovamente entrambe le viste, mostra i nuovi pareri e non riusa la risposta della prima scheda. La bozza resta non approvata, anche quando il testo ora coincide con la fonte.

Le verifiche distinguono una citazione ancora non identica (mostrata nella nuova scheda) da una fonte non verificabile (scheda non formata). File identico, revisione uguale, pareri vecchi o riferiti a un'altra pratica non passano come nuova revisione. Il file originale resta invariato e consultabile nello scenario locale; non sono stati aperti incarichi o inviate comunicazioni.

Cinque gruppi nuovi e 18 regressioni isolate in rete, Linux x86_64 e Python 3.12.16; solo dati sintetici e libreria standard. Nessuno store concorrente, provider, abbonamento, documento reale o modifica all'originale. Le risposte sono simulate, non sono prestate da persone reali.

Il nuovo filone è la ricerca professionale: nel primo test un riscontro a favore, un riscontro contrario e una lacuna restano distinti, anziché fondersi in una conclusione. Questo è un test separato dal collaudo di revisione.

## Riproduzione

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_correction_rehearsal test_correction_handoff test_review_choice_probe test_review_dossier_demo
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B correction_rehearsal.py
