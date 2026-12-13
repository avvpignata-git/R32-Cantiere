import json
from pathlib import Path
import subprocess
import sys
import tempfile

fixture = Path(sys.argv[1])
entry = Path(__file__).with_name("r05.py")
with tempfile.TemporaryDirectory() as temp:
    db = Path(temp)/"checkpoint.sqlite3"
    def call(action, actor, rev, expected, practice="SYN-01"):
        row = json.loads(subprocess.check_output([sys.executable,"-IB",str(entry),str(fixture),
                            str(db),action,actor,practice,str(rev)],timeout=10))
        if row["result"] != expected:
            raise AssertionError(row)
        print(json.dumps({"command": action, "actor":actor, **row},ensure_ascii=False))
        return row

    first = call("seed","executor-a",1,"checkpointed")
    second = call("advance","executor-b",2,"resumed")
    assert first["task"] == second["task"]
    assert second["motivation"] == "La nota è del 13."
    assert second["closing_before"] == "La nota è del 12."
    assert "anche nelle conclusioni" in second["instruction"]
    call("propose","skill-assistant-late",1,"stale-revision")
    call("propose","executor-b",2,"wrong-practice","SYN-02")
    call("propose","executor-a",2,"no-proposal")
    a = call("propose","executor-b",2,"proposed")
    b = call("propose","executor-b",2,"duplicate")
    assert a["proposal_rows"] == b["proposal_rows"] == 1
    assert a["proposal"] == b["proposal"] == "La nota è del 13."
    assert a["original_closing"] == b["original_closing"] == "La nota è del 12."
