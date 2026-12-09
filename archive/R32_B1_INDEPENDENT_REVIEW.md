# R32 – B1 – Riesecuzione e revisione indipendente

Sorgente: commit 2bb0debee4e78056984f1644150531aa94763f52. Pacchetto: https://drive.google.com/file/d/1ZW6sDREHCX2rJPVhoPqzmI5MsXJqXobz/view

Riesecuzione su clone isolato, HTTP loopback e SQLite reali su Linux cloud. Il revisore ha disattivato soltanto il controllo della versione in una copia, ricompilato offline e riprodotto il fallimento atteso (exit 1 al test della revisione obsoleta). Ha poi ripristinato il sorgente dal commit e rieseguito tutti i test: 24 su 24. Nessuna modifica al repo consegnato.

Il riavvio è del processo dopo commit (SIGKILL), non del mini durante scrittura. Il confronto del Frame rilegge la stessa rappresentazione canonica, non i byte del trasporto. Identità e pertinenza sono simulate: non c'è autenticazione di produzione. Non prova C4, che richiede il flusso di correzione attraverso l'esecutore sul mini.

## baseline.log

SHA-256 del log originale: b48052946cdc4eb8a26618d34916820991827bced2381968865382d6f66ae116

```text
PASS empty deterministic frame
PASS ingest creates original with exact independent SHA-256 for PEC and attachment
PASS same original is idempotent and keeps version
PASS same PEC and changed attachment conflicts
PASS rejects non-fixture data
PASS extraction is pending and byte locator resolves exactly against immutable bytes
PASS unprivileged actor denied without changing state
PASS stale version denied without changing state
PASS concurrent approvals commit exactly one transition
PASS committed approval cannot be superseded
PASS same synthetic case accepts a second distinct original
PASS reject records decision without promoting second fact
PASS first server was stopped abruptly
PASS new process serves byte-equivalent canonical JSON after restart
PASS SQLite integrity check
PASS SQLite preserves exact original PEC and attachment bytes
PASS SQLite contains exactly two unique originals and two final decisions
PASS database denies UPDATE of original
PASS database denies DELETE of original
PASS database denies INSERT of original
PASS database denies UPDATE of decision
PASS database denies DELETE of decision
PASS database denies INSERT of decision
PASS separate SQLite backup copy restores same Frame via HTTP
PASS TOTAL 24
```

## mutation.log

SHA-256 del log originale: 6d3699459210e74584dabe76896899e164e88b660c21b7b7da32061f56b17787

```text
PASS empty deterministic frame
PASS ingest creates original with exact independent SHA-256 for PEC and attachment
PASS same original is idempotent and keeps version
PASS same PEC and changed attachment conflicts
PASS rejects non-fixture data
PASS extraction is pending and byte locator resolves exactly against immutable bytes
PASS unprivileged actor denied without changing state
Traceback (most recent call last):
  File "test/check_http.py", line 67, in <module>
    check("stale version denied without changing state",code==409 and res["error"]=="stale_version" and get()==f)
  File "test/check_http.py", line 20, in check
    assert assertion, label
           ^^^^^^^^^
AssertionError: stale version denied without changing state
```

## restored.log

SHA-256 del log originale: b48052946cdc4eb8a26618d34916820991827bced2381968865382d6f66ae116

```text
PASS empty deterministic frame
PASS ingest creates original with exact independent SHA-256 for PEC and attachment
PASS same original is idempotent and keeps version
PASS same PEC and changed attachment conflicts
PASS rejects non-fixture data
PASS extraction is pending and byte locator resolves exactly against immutable bytes
PASS unprivileged actor denied without changing state
PASS stale version denied without changing state
PASS concurrent approvals commit exactly one transition
PASS committed approval cannot be superseded
PASS same synthetic case accepts a second distinct original
PASS reject records decision without promoting second fact
PASS first server was stopped abruptly
PASS new process serves byte-equivalent canonical JSON after restart
PASS SQLite integrity check
PASS SQLite preserves exact original PEC and attachment bytes
PASS SQLite contains exactly two unique originals and two final decisions
PASS database denies UPDATE of original
PASS database denies DELETE of original
PASS database denies INSERT of original
PASS database denies UPDATE of decision
PASS database denies DELETE of decision
PASS database denies INSERT of decision
PASS separate SQLite backup copy restores same Frame via HTTP
PASS TOTAL 24
```

