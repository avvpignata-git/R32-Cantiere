# R33 · T16 · Benchmark DOCX a ordine alternato

Prima osservazione macOS: +24% fork/genitore, variante misurata a blocchi sequenziali. Replica: quattro build separate con Rust 1.100.1, otto tornate a ordine ruotato e invertito, 500 cicli per variante e tornata sulle stesse cinque fixture. Ogni misurazione comprende lettura, salvataggio e rilettura. Il [runner macOS ARM64](https://github.com/avvpignata-git/R32-Cantiere/actions/runs/48248889537) ha emesso i dati grezzi, riscontrati con SHA-256 `2754aa6c43546bb96b5b6ffa0ae2275845983fd14aaba45de36d2757f7209d8c`. Entrambi i dataset superano i controlli di bilanciamento e conteggio di `bench_report.py`.

| Variante | Linux x86_64: mediana, ms | macOS ARM64: mediana, ms |
|---|---:|---:|
| Baseline WordCraft | 2,060 | 2,432 |
| Genitore del fork | 1,950 | 2,348 |
| Fork | 2,153 | 2,552 |
| Port a cinque file | 2,108 | 2,430 |

Confronti appaiati per tornata, mediana dell'incremento relativo:
- **Fork/genitore:** Linux +14,1% (da -16,5% a +25,6%), Mac +5,5% (da -3,2% a +23,5%).
- **Port/baseline:** Linux +4,1% (da -21,3% a +34,5%), Mac +2,2% (da -7,1% a +14,0%).

Il +24% iniziale non è confermato come costo tipico su Mac. Il port appare vicino alla baseline sulle fixture piccole; dispersione ampia, risultati non generalizzabili a documenti di produzione. Non confrontare i tempi assoluti fra due host differenti come misura della velocità del sistema operativo. Raccomandazione: tenere il port come candidato separato, non importare l'intero fork né assumere che sia qualificata la performance in produzione. Prima di promuoverlo, provare dimensioni diverse e file Word sintetici prodotti da strumenti indipendenti, mantenendo il controllo della semantica nei round-trip.
