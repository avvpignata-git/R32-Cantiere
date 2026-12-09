# DOCX move qualification

The benchmark uses synthetic documents only. No upstream source is stored here. The exact upstream/fork pins are in run.sh. Run on a clean trusted VM without secrets, with Rust 1.100.1, Python >=3.11 and Cargo. Supply Git repositories with the respective commits present (prefer shallow complete objects over partial clones). Run from any path:

```bash
RUST_BIN=/path/to/rust/bin CACHE=/path/to/clean/cache FETCH=1 \
  bash discovery/v2/qualification/docx-moves/run.sh /path/to/official /path/to/fork ./trial
python3 discovery/v2/qualification/docx-moves/assert_results.py ./trial/evidence/oracle.json
python3 discovery/v2/qualification/docx-moves/summarize.py ./trial/evidence
```

With a pre-populated cache omit FETCH. Build/test require Linux user and network namespaces or macOS arm64 with sandbox-exec. Network fetch does not run code. Each reduced dependency closure has its own lock; the build/test runs offline against that lock. The XML oracle treats DrawingML/VML compatibility branches as alternate renderings of one logical story, not additional stories. The test claims only the observed XML and text semantics, not full Word or schema interoperability.
