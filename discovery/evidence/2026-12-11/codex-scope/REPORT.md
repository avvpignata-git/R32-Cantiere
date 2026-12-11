# T16 — Cambio di revisione durante un turno Codex

Nel [run 48854384621](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48854384621), App Server ufficiale 0.177.0-alpha.2.1, Linux Ubuntu 22.04 con solo loopback nel namespace, quattro scenari hanno prodotto l'esito atteso:

| Scenario | Invii al simulatore | Esito |
|---|---:|---|
| Progetto iniziale errato | 0 | Fermato prima dell'avvio dei processi di prova |
| Revisione iniziale errata | 0 | Fermato prima dell'avvio dei processi di prova |
| Revisione corrente invariata | 1 | Un testo correlato al turno accettato |
| Revisione cambiata dopo l'invio | 1 | Testo correlato ricevuto ma scartato |

Nel quarto caso il simulatore cambia lo snapshot da v2 a v3 **dopo** aver verificato il pacchetto ricevuto e **prima** di restituire il testo. È un cambio deterministico di stato in memoria, non un test di persistenza, concorrenza distribuita o autorizzazioni. Non è stato usato un modello, un account o una quota.

I tre eventi prima non classificati sono `thread/started`, `warning` e `account/rateLimits/updated`. Il manifest dei nomi viene dal sorgente ufficiale del pin e il log non contiene i payload. L'evento della quota appare anche col simulatore senza account: da solo non prova il consumo di quote incluse o di crediti.

Passo successivo già avviato: anteprima locale della futura prova Codex Plus costruita direttamente dal pacchetto Rust sintetico. Tre test verificano il contenuto atteso, l'esclusione di dati non fittizi e il controllo del risultato sulla revisione. L'anteprima non invia nulla e non accede ad account. Ripetizione:
```sh
bash discovery/v2/qualification/codex-wire/qualify_plus_preview.sh NODE RUSTC
```
