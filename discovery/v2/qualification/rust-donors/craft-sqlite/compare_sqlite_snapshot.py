"""Generate a small ordinary SQLite database and compare with SQLite SELECT."""
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile


def encode(value):
    if value is None:
        return "null"
    if isinstance(value, int):
        return f"i:{value}"
    if isinstance(value, bytes):
        return "b:" + value.hex()
    return "t:" + value.encode().hex()


def main():
    binary = str(Path(sys.argv[1]).resolve())
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "fixture.sqlite"
        with sqlite3.connect(path) as db:
            db.execute("PRAGMA page_size=512")
            db.execute("CREATE TABLE probe (n INTEGER, label TEXT, payload BLOB)")
            values = [-2**63, -2**47, -2**31, -2**23, -2**15, -128, 0, 1, None, 2**63-1]
            db.executemany("INSERT INTO probe VALUES (?, ?, ?)",
                           [(n, "è" if i % 2 else "Päris", b"\0\xff" if i % 2 else b"")
                            for i, n in enumerate(values)])
            root = db.execute("SELECT rootpage FROM sqlite_schema WHERE name='probe'").fetchone()[0]
            rows = db.execute("SELECT rowid, n, label, payload FROM probe ORDER BY rowid").fetchall()
        expected = "".join(str(row[0]) + "\t" + "\t".join(map(encode, row[1:])) + "\n" for row in rows)
        result = subprocess.run([binary, str(path), str(root)], capture_output=True, check=True, text=True)
        assert result.stdout == expected
        print(f"SQLite {sqlite3.sqlite_version}: {len(rows)} rows; {len(rows)*4} fields exact.")
        cut = Path(tmp) / "cut.sqlite"
        cut.write_bytes(path.read_bytes()[:-1])
        fail = subprocess.run([binary, str(cut), str(root)], capture_output=True)
        assert fail.returncode != 0 and not fail.stdout
        print("Truncated snapshot: refused with no rows.")


if __name__ == "__main__":
    main()
