# R33 T16 — Pareri specialistici affiancati, senza votazione

Il prototipo conserva separatamente la posizione e la motivazione dei due specialisti con gli estratti pertinenti. Mostra il dissenso oppure la concordanza; in entrambi i casi lo stato rimane **decisione umana necessaria**. Nessuna promozione di una proposta, salvataggio o chiamata a un modello.

- Due ruoli distinti sono definiti nel registro di prova locale e vengono mostrati in ordine stabile, non nell'ordine di arrivo. Un parere non assegna il ruolo a se stesso.
- Progetto, incarico e revisione devono corrispondere, così come bozza e numero della selezione. Pareri duplicati, attribuiti a un'altra risorsa, vecchi o riferiti alla bozza sbagliata non formano una scheda.
- Da uno a quattro riferimenti per parere. Si riusa il controllo locale della bozza attiva: nessun estratto fuori ramo o obsoleto, errore generico se manca una fonte. Il testo semplice mostra gli estratti con identità e revisione; le stringhe dei pareri non possono introdurre una falsa riga di stato con un carattere di controllo.
- Sette gruppi nuovi e 12 regressioni, su fixture in memoria e libreria standard. Linux x86_64, Python 3.12.16 e namespace di rete separato.

Gli estratti verificati sono ricondotti al testo della copia locale, **non** dimostrano che una motivazione sia giuridicamente fondata o che due agenti siano effettivamente indipendenti. Le attribuzioni vengono dalle fixture fidate; non si provano autenticazione, concorrenza, pubblicazione, policy di produzione, Frame o provider. Nessun codice donatore è stato eseguito o acquisito.

Il lotto successivo parte da una distinzione concreta: una parafrasi non è una citazione letterale. Il primo test è a parte e non è incluso nei 19 di questa scheda.

## Riproduzione

Dalla cartella di qualificazione:

    unshare -Urn env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B -m unittest -v test_specialist_review test_review_packet test_branch_sources
    env -i PATH=/usr/bin:/bin LC_ALL=C /usr/bin/python3 -B specialist_review_example.py
