# R33/T16 — Criterio inderogabile di qualità: citazione fedele

L'incarico fittizio chiede una nota specifica da un documento Word. La stessa frase appare anche nel corpo. Il banco scrive un artefatto di risposta e lo confronta con una fonte verificata da un oracolo OOXML indipendente: file effettivo, pratica e revisione correnti, posizione e impronta esatte, testo letterale e distinzione fra citazione e parafrasi. Tutti devono passare. Tempi e costi sono valori fittizi, visibili ai fini del confronto soltanto dopo il superamento dei criteri.

Quattro casi nuovi: passa la variante con la nota esatta, anche se rappresentata come più lenta e costosa; fallisce la frase identica dal corpo, anche a costo e latenza zero; falliscono parafrasi o testo abbellito; falliscono consegna mancante, pratica sbagliata o versione obsoleta. Passati anche 17 test Rust e 3 Node di regressione. Il banco usa solo dati inventati e non interroga modelli. Non misura qualità giuridica complessiva, correttezza di un parere o performance reali.

Il riferimento metodologico è la [rubrica per deliverable di Harvey LAB](https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md), non i loro casi, dati, codice o giudici. Il controllo R33 qui è deterministico e circoscritto alla fedeltà della citazione. Non sostituisce criteri giuridici, verifica delle fonti esterne o revisione umana.

Ripetere da fonti pulite con `bash discovery/v2/qualification/docx-source/qualify_context_source.sh DONOR_GIT CARGO RUSTC CACHE NODE`; donatore qualificato `storytold/craft-libs@4d175476c6d1f5edc677553509cf88e5178de228`, compilazione isolata `--locked --offline`. Nessun invio, spesa o acquisizione definitiva.
