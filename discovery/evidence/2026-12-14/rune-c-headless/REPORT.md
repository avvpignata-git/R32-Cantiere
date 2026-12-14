# C3 · Variante C: tre librerie Rune senza applicazione né server

**Esecuzione effettiva**, Linux x86_64, Rust 1.100.1, release, ambiente
senza rete. Compilati i tre crate del [banco canonico R33](https://github.com/avvpignata-git/R32-Cantiere/tree/de389581b4ffa2040286d022ff6af8ed980a1e9a/discovery/evidence/r33-rune)
derivati da [Rune 2f3114d](https://github.com/anomalyco/opencode-rune/tree/2f3114d433a17e55a5221431f8d2b3cc1d746713).
Nessun file dei tre crate modificato. Cinque gruppi riusciti: tre
preesistenti (il differenziale del banco, ritrovamento contro citazione,
distinzione origine/revisione), due [nuovi](literal.rs). Dati inventati.

| Crate | Funzione riusabile senza l’applicazione | Limite da non importare |
|---|---|---|
| opencode-search | Ricerca tollerante e riapertura di una porzione UTF-8 originale | «citta» trova tre forme; «città» due ortograficamente equivalenti, solo una identica alla citazione in byte. Stessi testo e offset possono sopravvivere quando cambia il contesto, anche una negazione. Origine, revisione, integrità e semantica restano in R33/ArtCraft. |
| office-protocol | Scambio di messaggio più contenuto binario con round trip e lettura incompleta respinta nel banco già presente | Non apre o modifica il documento. Il riconoscimento del tipo nel banco accetta DOCX, non PDF. Non sostituisce ArtCraft né costituisce una prova d'interoperabilità con il visualizzatore. |
| rune-parts | Controllo della struttura e del budget di una scheda con il crate esistente | Non offre resa, accessibilità, persistenza o validazione del contenuto. Non serve duplicare la scheda se l'interfaccia selezionata la può già rendere. |

## Differenziale del banco (non prestazioni di una scrivania)

Una nuova esecuzione misurata su 10.000 stringhe, 100 giri caldi per
metodo dopo 10 di riscaldamento. Risultati identici per le quattro
query di questo corpus; il riferimento è una scansione Rust per
sottostringa esatta, non offre le medesime funzioni Unicode su tutti
i corpora. Dati grezzi in [sample.log](sample.log).

| Query | Indice p50 / p95 | Scansione esatta p50 / p95 |
|---|---:|---:|
| quindici giorni | 0,021 / 0,025 ms | 0,214 / 0,227 ms |
| è stata | 9,387 / 10,503 ms | 0,211 / 0,225 ms |
| stata | 0,562 / 0,615 ms | 0,148 / 0,190 ms |
| è stata ricevuta quindici giorni | 9,356 / 10,932 ms | 0,499 / 0,546 ms |

Costruzione indice ~21,7 ms, stima heap del crate 18.393.516 byte,
picco del processo del test 21.092 KiB. La ricerca accentata qui
ripiega sulla normalizzazione delle righe mappate (si veda SlabFind
nel blob d5d18df305937f1abda8392286b6a317a77f5231). Non si inferisce
un vantaggio uniforme o una soglia di produzione. Non misurati:
avvio app/ricerca a freddo, consumo energetico, accessibilità, ripresa
fra macchine e cambio modello, interventi manuali, macOS.

## Riproduzione e perimetro di acquisizione

Avviare `sh reproduce.sh /checkout/R32-Cantiere /path/cargo /path/rustc`,
con il commit del banco presente e supporto namespace utente/rete.
[Inventario](closure.tsv): 35 pacchetti registry confrontati con SHA-256
del Cargo.lock (digest 873895f5427485d73aacf0493ea4126670b189902e0b61d1714e0835a86684d5);
manifesta le licenze dichiarate ed evidenzia gli otto pacchetti con
build.rs. Solo distribuzioni del lock acquisite, nessuna inclusa nel deposito.
Compilazione ed esecuzione appartate senza rete; l'inventario non
sostituisce verifica degli avvisi, attribuzione e condizioni di distribuzione.

C è praticabile per queste primitive: non è una scrivania. La misura
e l'ampiezza funzionale non giustificano B (nuova applicazione). Il
prossimo confronto utile è restringere le primitive necessarie a
ricerca letterale/normalizzata e tenere l’identità della fonte e lo
stato d’incarico fuori dalla libreria; la necessità di una nuova UI va
misurata nel confronto autorizzato con le applicazioni reali.
