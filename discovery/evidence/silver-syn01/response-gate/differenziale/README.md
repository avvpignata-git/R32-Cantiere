# SYN-01 · Contraddizione aggiunta e richiami scambiati

Sulla [revisione di prova della Direzione](https://github.com/avvpignata-git/R32-Cantiere/tree/6aae3a66f735e2cf4e564e1f940df1bea0d6b329/R33/silver), `python3 contestazioni.py` accetta la replica integra e localizza i 26 negativi originali. Nel controllo differenziale, la frase aggiunta che dà per certa la consegna di B non tocca i passaggi testati e passa il controllo originale; lo scambio degli allegati 2 e 3 **è già respinto** dal controllo originale, con due riscontri mancanti.

L'estensione mantiene i 26 rilievi originali e:

- respinge e localizza per riga la frase incompatibile sia in coda, sia incorporata nel paragrafo della consegna;
- per ciascuno dei due richiami scambiati, separa il riferimento atteso da quello effettivamente scritto (2→3 alla riga 7, 3→2 alla riga 11).

L'intera replica sintetica di controllo è fissata per impronta. Il confronto delle righe è una barriera per questa regressione chiusa: segnala qualsiasi variazione non approvata, anche se lecita, e non determina se una frase nuova sia contraddittoria. La localizzazione dei richiami usa le due occorrenze note del banco. Non usare il risultato per giudicare nuove risposte. Nessun servizio o modello eseguito; nessuna modifica a Replica, Bozza o Drive.

## Riproduzione

Usare una copia locale di `R33/silver` alla revisione indicata sopra. Copiare in quella cartella `guardia_contestazioni.py` e `test_guardia_contestazioni.py`, poi eseguire:

```sh
python3 -B contestazioni.py
python3 -B -m unittest -v contestazioni test_guardia_contestazioni
python3 -B guardia_contestazioni.py replica.md replica.md
```

Per una variante passare il suo percorso come secondo argomento. Il comando restituisce 0 per il controllo positivo e 1 con i rilievi per una replica differente. La verifica locale è stata eseguita senza rete.
