# R33 T16 | Avvio del controllo Gemini in profilo sintetico

Il controllo locale vale soltanto per il file di prova amministrato dal progetto. Se extra non è il booleano falso, se mancano i dinieghi, oppure se compaiono un override del provider, un endpoint, una chiave o un duplicato, il percorso ammesso si ferma prima di invocare il runner. Un input ammesso inoltra gli stessi byte a un solo comando fisso di sola lettura: `agy usage --json`.

Otto test di unità passati (quattro sul controllo del profilo e quattro sulla chiamata con spy). Il test con il binario ufficiale Antigravity CLI 1.5.27 in ambiente Linux senza rete, privo di account, apre e legge il file sintetico montato in sola lettura e chiede il login, senza stdout di quota. Nessuna richiesta a Gemini o spesa. Ciò non conferma applicazione dei dinieghi o del prezzo con sessione autenticata. Il comando di qualifica con controlli negativi resta distinto dal percorso ammesso.

Riproduzione dalla cartella del codice (Python 3; per la seconda riga Linux con bwrap/unshare e binario di rilascio verificato):
```sh
python3 -B -m unittest -v test_admitted_offline_probe test_synthetic_profile_gate
python3 -B admitted_offline_probe.py /percorso/del/binario-ufficiale-verificato
```

Per il prossimo passaggio è già pronta una prima griglia degli esiti della sessione autenticata: distingue risposta, quota effettivamente attribuibile e assenza di extra. Su questo branch non si ripete la prova Codex già seguita nella PR #6, non si leggono credenziali e non si lancia una richiesta a un provider.
