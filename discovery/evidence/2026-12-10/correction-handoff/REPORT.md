# R33 T16 — Dalla revisione a una proposta di correzione

Una risposta simulata «rimanda in correzione» può generare una proposta per il redattore della pratica. Nell'esempio la consegna indica il paragrafo, quale versione non coincide con la fonte, il passaggio verificato da ricontrollare e la necessità di una nuova revisione. Il redattore è distinto dal revisore e appartiene allo stesso incarico nella rubrica di prova.

Il prototipo conserva l'identità della scheda e del file da correggere, ma non scrive nella bozza, non invia la consegna e non apre un incarico. «Prosegui la revisione» non avvia la correzione. La proposta non si forma se è cambiato un parere, la risposta o la fonte sono vecchie, il redattore non è assegnato al caso, o il controllo non trova alcuna citazione difforme.

Sei gruppi di prova nuovi e 12 regressioni, su Linux x86_64 con Python 3.12.16 e rete isolata. I pareri, le fonti e il documento sono fittizi. Nessun sistema di assegnazione reale, approvazione, autenticazione, Frame o provider.

Il lotto successivo è già partito: una bozza corretta fornita come fixture autonoma rientra in revisione come nuova versione, senza acquisire l'approvazione della precedente. Il primo test è separato dai 18 di questo rapporto.

## Riproduzione

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_correction_handoff test_review_choice_probe test_review_dossier_demo
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B correction_handoff_example.py
