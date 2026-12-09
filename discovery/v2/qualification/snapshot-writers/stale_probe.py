"""Record current single-writer semantics of the experimental snapshot CLI."""
import json
from pathlib import Path
import tempfile
import sys
from batch import publish

exe = Path(sys.argv[1]).resolve(strict=True)
one = (b'{"evidence_id":"neutral","analysis_profile":null,"normalized_result":{"n":1}}', "rea")
two = (b'{"evidence_id":"neutral","analysis_profile":null,"normalized_result":{"n":2}}', "rea")
with tempfile.TemporaryDirectory() as work:
    path = Path(work) / "frame.json"
    newest = publish([two], 2, exe, path)
    stale = publish([one], 1, exe, path)
    assert newest != stale
    assert path.read_bytes() == stale and json.loads(path.read_bytes())["generation"] == 1
print("Single-writer snapshot CLI accepts stale generation 1 after generation 2; atomic replace alone is not optimistic concurrency.")
