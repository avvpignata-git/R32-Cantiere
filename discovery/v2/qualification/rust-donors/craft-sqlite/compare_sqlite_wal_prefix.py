"""SQLite SELECT is an independent oracle; Rust only reports an intact prefix."""
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile


def fixture_query(path):
    with closing(sqlite3.connect(path)) as db:
        return db.execute("SELECT label FROM probe").fetchone()[0]


def check_case(binary, directory, label, base, candidate, expected_prefix, expected_value):
    root = directory / label
    root.mkdir()
    path = root / "probe.sqlite"
    wal = root / "probe.sqlite-wal"
    path.write_bytes(base)
    wal.write_bytes(candidate)
    found = int(subprocess.check_output([binary, str(path), str(wal)], text=True))
    assert found == expected_prefix, (label, found, expected_prefix)
    # The unmodified SQLite library interprets the copied DB and optional WAL.
    assert fixture_query(path) == expected_value
    print(f"{label}: prefisso {found} byte, SELECT = {expected_value}.")


def main():
    binary = str(Path(sys.argv[1]).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        path = work / "live.sqlite"
        wal = work / "live.sqlite-wal"
        with closing(sqlite3.connect(path)) as db:
            db.execute("PRAGMA page_size=512")
            assert db.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
            db.execute("PRAGMA wal_autocheckpoint=0")
            db.execute("CREATE TABLE probe (label TEXT)")
            db.execute("INSERT INTO probe VALUES ('iniziale')")
            db.commit()
            assert db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()[0] == 0
            base = path.read_bytes()
            prefixes = []
            for value in ("prima", "seconda"):
                db.execute("UPDATE probe SET label = ?", (value,))
                db.commit()
                assert db.execute("SELECT label FROM probe").fetchone() == (value,)
                prefixes.append(wal.read_bytes())
                assert path.read_bytes() == base
            first, second = prefixes
            assert len(first) == 568 and len(second) == 1104 and second.startswith(first)
            check_case(binary, work, "solo-base", base, b"", 0, "iniziale")
            check_case(binary, work, "primo-commit", base, first, len(first), "prima")
            check_case(binary, work, "due-commit", base, second, len(second), "seconda")
            check_case(binary, work, "ultimo-frame-incompleto", base, second[:-1], len(first), "prima")
            check_case(binary, work, "coda-incompleta", base, second + b"coda", len(second), "seconda")
            assert db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()[0] == 0
            check_case(binary, work, "dopo-checkpoint", path.read_bytes(), b"", 0, "seconda")


if __name__ == "__main__":
    main()
