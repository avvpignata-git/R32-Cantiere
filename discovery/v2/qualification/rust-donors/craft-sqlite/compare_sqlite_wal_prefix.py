"""Initial scanner test with a real WAL emitted by the test SQLite connection."""
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile


def main():
    binary = str(Path(sys.argv[1]).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "fixture.sqlite"
        with closing(sqlite3.connect(path)) as db:
            db.execute("PRAGMA page_size=512")
            assert db.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal"
            db.execute("PRAGMA wal_autocheckpoint=0")
            db.execute("CREATE TABLE probe (label TEXT)")
            db.execute("INSERT INTO probe VALUES ('prima')")
            db.commit()
            assert db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()[0] == 0
            db.execute("UPDATE probe SET label = 'dopo'")
            db.commit()
            assert db.execute("SELECT label FROM probe").fetchone() == ("dopo",)
            wal = Path(f"{path}-wal")
            copy = Path(tmp) / "offline-copy.wal"
            raw = wal.read_bytes()
            assert len(raw) >= 568
            for suffix in (b"", b"traccia-non-completa"):
                copy.write_bytes(raw + suffix)
                observed = subprocess.check_output([binary, str(path), str(copy)], text=True)
                assert int(observed) == len(raw)
            print(f"WAL SQLite reale della fixture: {len(raw)} byte confermati; coda incompleta non inclusa.")


if __name__ == "__main__":
    main()
