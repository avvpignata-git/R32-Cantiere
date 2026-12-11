# T16 — Primo collaudo su runner pubblico

Il [run 48837968419](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48837968419) su Ubuntu 22.04 ha scaricato e verificato il binario previsto. Nel controllo in rete isolata il client ha ricevuto una notifica inattesa e si è fermato, quindi non prova l'apertura della sessione. L'avvio e il download sono verificati; il tipo di evento non era ancora tracciato nel primo run.

Il tentativo diagnostico aggiunge esclusivamente l'etichetta della notifica per un elenco chiuso di nomi noti, senza contenuto, URL, identificatori o dati di account. Il blocco resta identico. Quattro test fittizi passati dopo la modifica.
