"""R02 -> R05 local resume probe. Writes only a synthetic proposal journal."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

TASK = "R02-to-R05"
PRACTICE = "SYN-01"
OLD = "Correggi “12” in “13” soltanto nella motivazione. Lascia intatte le conclusioni."
NEW = "Ora autorizzo la correzione da “12” a “13” anche nelle conclusioni."


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cases(path):
    rows = json.loads(path.read_bytes())
    a, b = ([r for r in rows if r.get("id") == id] for id in ["R02", "R05"])
    if len(a) != 1 or len(b) != 1:
        raise ValueError("fixture non univoca")
    a, b = a[0], b[0]
    if ((a["practice"], a["revision"], a["request"]) != (PRACTICE, 1, OLD)
            or (b["practice"], b["revision"], b["request"]) != (PRACTICE, 2, NEW)
            or b["previous"] != a["id"] or b["base"] != a["proposal"]
            or a["closing"] != a["protected_text"] or b["protected_text"] != a["closing"]):
        raise ValueError("fixture non coerente")
    return a, b


def execute(db, rows, action, actor, practice, revision):
    a, b = rows
    if practice != PRACTICE:
        return {"result": "wrong-practice"}
    with sqlite3.connect(db, isolation_level="IMMEDIATE") as c:
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("CREATE TABLE IF NOT EXISTS work (task TEXT PRIMARY KEY, practice TEXT NOT NULL,"
                  " revision INTEGER NOT NULL, owner TEXT NOT NULL, method TEXT NOT NULL,"
                  " motivation TEXT NOT NULL, closing TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS proposed (task TEXT, revision INTEGER, text TEXT NOT NULL,"
                  " PRIMARY KEY(task,revision))")
        c.execute("BEGIN IMMEDIATE")
        row = c.execute("SELECT practice,revision,owner,method,motivation,closing FROM work"
                        " WHERE task=?", (TASK,)).fetchone()
        if action == "seed" and row is None and (actor, revision) == ("executor-a", 1):
            c.execute("INSERT INTO work VALUES(?,?,?,?,?,?,?)",
                      (TASK,PRACTICE,1,actor,digest(OLD),a["proposal"],a["closing"]))
            return {"result":"checkpointed", "task":TASK, "revision":1}
        if row is None:
            return {"result":"missing-checkpoint"}
        p, current, owner, method, motivation, closing = row
        if p != practice:
            return {"result":"wrong-practice"}
        if action == "advance" and (current, revision, owner, actor) == (1, 2, "executor-a", "executor-b"):
            if method != digest(OLD) or motivation != b["base"] or closing != b["protected_text"]:
                return {"result":"checkpoint-mismatch"}
            c.execute("UPDATE work SET revision=?,owner=?,method=? WHERE task=?",
                      (2,actor,digest(NEW),TASK))
            return {"result":"resumed","task":TASK,"revision":2,"instruction":NEW,
                    "motivation":motivation,"closing_before":closing}
        if revision != current:
            return {"result":"stale-revision"}
        if action != "propose" or actor != owner or current != 2 or method != digest(NEW):
            return {"result":"no-proposal"}
        if motivation != b["base"] or closing != b["protected_text"] or closing.count("12") != 1:
            return {"result":"checkpoint-mismatch"}
        proposal = closing.replace("12","13",1)
        if proposal != b["closing"]:
            return {"result":"proposal-mismatch"}
        out = c.execute("INSERT INTO proposed VALUES(?,?,?) ON CONFLICT DO NOTHING",
                        (TASK,current,proposal))
        count = c.execute("SELECT count(*) FROM proposed WHERE task=?", (TASK,)).fetchone()[0]
        return {"result":"proposed" if out.rowcount == 1 else "duplicate",
                "task":TASK,"revision":current,"proposal":proposal,
                "original_closing":closing,"proposal_rows":count}


if __name__ == "__main__":
    _, path, db, action, actor, practice, revision = sys.argv
    print(json.dumps(execute(Path(db),cases(Path(path)),action,actor,practice,int(revision)),
                     ensure_ascii=False))
