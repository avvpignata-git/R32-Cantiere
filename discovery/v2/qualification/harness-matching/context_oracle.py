"""Decode the exact emitted packet using the independent Python JSON reader."""
import json
from pathlib import Path
import sys

def unique(items):
    result = dict(items)
    assert len(result) == len(items)
    return result

def expected():
    kinds = ("studio_rules specialist_skills practice_area_rules project_overview "
             "issue evidence_refs current_task").split()
    texts = [
        "Regola: «È» e e\u0301", 'Test "sì" | no', "Riga 1\r\nRiga 2\tFine",
        "Cartella\\fonte", "Il termine è di quindici giorni", "𐐷 | 😀 \u2028\u2029",
        '"}],"project":"ALTRO","layers":[{"text":"LITERALE',
    ]
    return {"schema": "r33-lab-1", "project": "demo-a",
            "layers": [{"kind": k, "scope": "studio" if i < 3 else "demo-a",
                        "revision": "v2", "text": t}
                       for i, (k, t) in enumerate(zip(kinds, texts, strict=True))],
            "sources": [{"id": "local", "text": 'Estratto\\"\n\tÈ'}]}

raw = Path(sys.argv[1]).read_bytes()
a,b,empty = raw.split(b"\n")
assert not empty
assert json.loads(a, object_pairs_hook=unique) == expected()
assert json.loads(b) == "".join(map(chr, range(32)))
print(f"Python: exact seven layers, one source, 32 C0 characters; packet={len(a)} bytes.")
