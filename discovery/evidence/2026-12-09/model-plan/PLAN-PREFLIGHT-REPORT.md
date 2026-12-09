# R33/T16 | Verifica preliminare per una sola prova con la quota inclusa

**Esito:** un controllo sperimentale distingue il riscontro offline da una verifica effettuata dal titolare. Una conferma valida si lega a un fornitore, al canale nativo, a un profilo locale e alla verifica recente di quota inclusa disponibile e addebiti extra disattivati. Non viene invocato nessun modello o servizio.

## Prove di laboratorio

- Otto test passati offline su Linux. Una sola riserva su due processi concorrenti; lo stato resta consumato alla riapertura del database, anche se non si osserva un riscontro dopo la riserva. Un riferimento di approvazione già registrato non crea un secondo permesso. Rifiutati fornitore o profilo diverso, conferma scaduta, credenziale API, quota esaurita, costi extra non esclusi e semplice riscontro offline.
- Persistenza sperimentale SQLite, libreria standard Python. Identificatori opachi e alias locali, nessun token, email o dato di fatturazione. Il file è privato e deve stare in una directory locale fidata; il controllo non fornisce autenticazione distribuita, non prova le impostazioni del fornitore e non esegue inferenze. Il tempo e l'evento di conferma devono arrivare da un componente fidato; un record sintetico non è consenso.
- Per riprodurre in ambiente isolato: `python3 -W error::ResourceWarning -m unittest -v` nella cartella del prototipo. Nessun componente o licenza di un provider incorporati.

## Prova reale consigliata: Gemini via Antigravity personale

1. Il titolare usa il client ufficiale sul proprio computer, con l'account personale del piano che vuole provare. Non comunica credenziali o token. Per il test R33 si sceglie l'accesso personale `oauth-personal` documentato in [Antigravity ACP](https://antigravity.google/docs/ide/extensions/acp/): niente Workspace/Enterprise, chiavi API, endpoint personalizzati o fallback.
2. Nelle impostazioni, controllare quota residua del modello Gemini scelto e che **AI Credit Overages** sia **Never** ([piani e utilizzo](https://antigravity.google/docs/plans/)). Verificare che non sia selezionata una chiave Gemini. Se una condizione non è verificabile, si ferma la prova.
3. Con consenso esplicito, eseguire un solo turno sintetico sullo stesso client e profilo, ad es. «Rispondi soltanto con R33-TEST», senza strumenti, file, dati dello studio o tentativi automatici. Annotare prima/dopo quota inclusa, crediti e modello, senza catturare dati dell'account. Se il pannello non mostra un cambiamento per un turno piccolo, segnare attribuzione non conclusiva e non riprovare per forzarla.
4. Approvare un uso di prova non autorizza cambi di piano, acquisti, estensione ad altri fornitori o automazioni di inferenza. Il collaudo di fatturazione resta da eseguire.

La via Claude è il [client originale con il piano idoneo](https://support.claude.com/it/articles/11145838-usa-claude-code-con-il-tuo-piano-pro-max-o-ultra), senza chiave API; GPT resta soggetto alla distinta [idoneità di accesso del client](https://developers.openai.com/siwc/token-sharing-open-source/codex-app-server). Nessun acquisto risulta necessario per le prove offline. Nessun piano specifico è stato verificato sull'account di Carlo.

**Lotto successivo avviato:** diagnostica comune per GPT, Gemini e Claude. La prima esecuzione sui tre riscontri nativi registrati restituisce «accesso richiesto», «quota non verificata» e «invio non consentito» per tutti e tre. La diagnostica non si sostituisce al controllo quota.
