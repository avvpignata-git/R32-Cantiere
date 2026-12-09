"""Regression for source-supplied IDs; old and new projections actually use the CLI."""
from evidence_import import adapt
from projection import ref
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile

exe = Path(sys.argv[1]).resolve(strict=True)
data = b'{"id":"SYNTHETIC_OMIT_ID","subject":{"name":"SYNTHETIC_OMIT_NAME"},"operation":"SYNTHETIC_OMIT_OP","result":{"body":"SYNTHETIC_OMIT_BODY"},"environment":{}}'
rea = b'{"evidence_id":"SYNTHETIC_OMIT_ID","analysis_profile":null,"normalized_result":{"body":"SYNTHETIC_OMIT_OTHER"}}'

def snapshot(path, refs):
    body = {"schema_version": 1, "generation": 1,
            "content": json.dumps(refs, sort_keys=True, separators=(",", ":"))}
    subprocess.run([exe, path], input=json.dumps(body).encode(), check=True)
    return path.read_bytes()

with tempfile.TemporaryDirectory() as work:
    root = Path(work)
    prior = adapt(data, "craft-anything")
    previous_keys = ("source", "source_id", "input_sha256", "r33_sha256", "trust", "source_id_verified")
    previous = snapshot(root / "previous.json", [{k: prior[k] for k in previous_keys}])
    assert b"SYNTHETIC_OMIT_ID" in previous
    assert b"SYNTHETIC_OMIT_BODY" not in previous

    refs = [ref(data, "craft-anything"), ref(rea, "rea")]
    actual = snapshot(root / "new.json", refs)
    assert b"SYNTHETIC_OMIT_" not in actual
    assert json.loads(json.loads(actual)["content"]) == refs
    assert len({r["local_id"] for r in refs}) == 2
    assert all(re.fullmatch(r"r33-[0-9a-f]{64}", r["local_id"]) for r in refs)
    assert all(re.fullmatch(r"[0-9a-f]{40}", r["reference_revision"]) for r in refs)

print("Old projection retained the sent ID; the minimized projection preserves opaque distinct IDs and excludes all sent markers.")
