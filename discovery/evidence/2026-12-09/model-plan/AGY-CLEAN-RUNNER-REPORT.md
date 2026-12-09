# R33 T16 | Riproduzione di Antigravity da un runner pulito
9 dicembre 2026 · Linux x86_64 · Nessun account o inferenza

**Esito:** predisposto e verificato il passaggio mancante per un runner Linux senza Antigravity. Il programma scarica la release ufficiale 1.5.27 già qualificata e la prepara in una nuova directory privata, senza eseguire l'installer, modificare PATH o leggere profili. Può usare anche un archivio già scaricato, sottoposto agli stessi controlli. Non è un'installazione nell'ambiente Work o sul computer di Carlo.

- HTTPS verso l'URL pubblico fissato, senza seguire reindirizzamenti. Lunghezza e SHA-512 dell'archivio confrontati con il pin del [manifest Google](https://antigravity-cli-auto-updater-974169037036.us-central1.run.app/manifests/linux_amd64.json). I valori sono di una release specifica, non del manifest mobile corrente. Il digest verifica integrità rispetto al manifest HTTPS, non è una firma separata.
- Tratta il tar come flusso di dati ed estrae solo il singolo file regolare atteso. Verifica lunghezza e SHA-256 del binario prima di renderlo eseguibile; un errore rimuove la copia provvisoria.
- Verificati tre percorsi sul computer di prova: download HTTPS in una directory vuota, archivio locale e copia corrotta (rifiutata, nessun residuo). I due binari validi hanno la stessa impronta. Eseguito il controllo quota già pubblicato su entrambe le copie in profilo temporaneo isolato e senza rete: stesso esito «login richiesto». Non invia un prompt e non verifica il piano.

Dalla radice del checkout T16, su Linux x86_64:
```sh
lab=$(mktemp -d)
bin=$(python3 -B discovery/v2/qualification/model-plan/gemini-cli/stage_agy_linux.py --parent "$lab")
python3 -B discovery/v2/qualification/model-plan/gemini-cli/admitted_offline_probe.py "$bin"
```
Il secondo comando richiede unshare e bubblewrap. Se il runner non permette l'isolamento, non sostituirlo con una prova sul profilo personale. Il codice non attiva logins, extra o accessi cloud. Il binario Google non viene redistribuito.

Prossimo lavoro avviato: percorso Windows nativo. Verificata la pagina [Download Google](https://antigravity.google/download/) e letto senza eseguirlo l'installer PowerShell ufficiale: usa un manifest in base all'architettura e confronta SHA-512. Qualificare distribuzione, profilo isolato e accesso ufficiale sul sistema effettivo, senza far passare il risultato Linux per un risultato Windows.
