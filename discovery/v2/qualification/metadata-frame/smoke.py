"""One experimental handoff, synthetic data only. No raw payload enters the Frame."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from evidence_import import adapt

exe = Path(sys.argv[1]).resolve(strict=True)
sample = b'{"id":"ev_fixture","subject":{"kind":"synthetic"},"operation":"fixture","result":{"note":"SYNTHETIC_RAW_DO_NOT_STORE"},"environment":{}}'

def stage(raw, generation, path):
    evidence = adapt(raw, "craft-anything")
    keep = {key: evidence[key] for key in ("source", "source_id", "input_sha256", "r33_sha256", "trust", "source_id_verified")}
    frame = {"schema_version": 1, "generation": generation, "content": json.dumps(keep, separators=(",", ":"), sort_keys=True)}
    subprocess.run([exe, path], input=json.dumps(frame).encode(), check=True)
    return keep

with tempfile.TemporaryDirectory() as work:
    path = Path(work) / "frame.json"
    expected = stage(sample, 1, path)
    stored = path.read_bytes()
    actual = json.loads(stored)
    assert actual["generation"] == 1
    assert json.loads(actual["content"]) == expected
    assert expected["trust"] == "untrusted" and expected["source_id_verified"] is False
    assert b"SYNTHETIC_RAW_DO_NOT_STORE" not in stored
    try:
        stage(sample[:-1], 2, path)
    except ValueError:
        pass
    else:
        raise AssertionError("incomplete evidence accepted")
    assert path.read_bytes() == stored

print("Synthetic metadata-only handoff passed; invalid input preserves the prior snapshot.")
