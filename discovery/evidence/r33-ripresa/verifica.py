"""Prova di contratto R33. Python 3, due database SQLite temporanei, nessuna rete."""
import os, sqlite3, tempfile, subprocess, sys
from pathlib import Path

def db(name):
    return sqlite3.connect(name + '.db', isolation_level=None)

def worker(outcome):
    local, remote = db('local'), db('remote')
    assert local.execute("UPDATE job SET phase='incerto' WHERE epoch=1 AND phase='pronto'").rowcount == 1
    remote.execute("INSERT INTO effects VALUES ('op1', ?)", (outcome,))
    os._exit(23)  # caduta dopo commit esterno, prima del riscontro

def recover(visible):
    local, remote = db('local'), db('remote')
    assert local.execute("UPDATE job SET epoch=2 WHERE epoch=1 AND phase='incerto'").rowcount == 1
    assert local.execute("UPDATE job SET phase='chiuso' WHERE epoch=1").rowcount == 0
    result = remote.execute("SELECT payload FROM effects WHERE id='op1'").fetchall() if visible else None
    status = 'sospeso' if result is None else 'confermato' if result == [('testo-A',)] else 'conflitto'
    assert local.execute("UPDATE job SET phase=? WHERE epoch=2 AND phase='incerto'", (status,)).rowcount == 1
    return status

def run():
    script = str(Path(__file__).resolve())
    for payload,visible,expected in [('testo-A',True,'confermato'),('testo-A',False,'sospeso'),('testo-B',True,'conflitto')]:
        with tempfile.TemporaryDirectory() as tmp:
            home = os.getcwd()
            os.chdir(tmp)
            local,remote = db('local'),db('remote')
            local.execute("CREATE TABLE job(epoch INTEGER, phase TEXT)")
            local.execute("INSERT INTO job VALUES(1,'pronto')")
            remote.execute("CREATE TABLE effects(id TEXT, payload TEXT)")
            assert subprocess.run([sys.executable,script,payload]).returncode == 23
            assert recover(visible) == expected
            assert remote.execute("SELECT COUNT(*) FROM effects").fetchone() == (1,)
            assert local.execute("SELECT * FROM job").fetchone() == (2,expected)
            print(expected)
            local.close()
            remote.close()
            os.chdir(home)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Attivare le asserzioni")
    worker(sys.argv[1]) if len(sys.argv)>1 else run()
