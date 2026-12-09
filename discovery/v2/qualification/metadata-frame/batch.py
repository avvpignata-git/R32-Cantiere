"""Experimental single-writer handoff, metadata only, for the synthetic T16 CLI."""
import json
from pathlib import Path
import subprocess

from projection import ref

MAX_RECORDS = 32
MAX_TOTAL_BYTES = 2 * 1024 * 1024
MAX_SNAPSHOT_BYTES = 1024 * 1024


def _json(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False)


def encode_batch(records, generation):
    if type(generation) is not int or not 1 <= generation < 1 << 64:
        raise ValueError("Invalid snapshot generation")
    cells = {}
    total = 0
    count = 0
    for raw, source in records:
        count += 1
        if count > MAX_RECORDS or not isinstance(raw, bytes):
            raise ValueError("Invalid record count or input type")
        total += len(raw)
        if total > MAX_TOTAL_BYTES:
            raise ValueError("Oversized evidence batch")
        item = ref(raw, source)
        key = item["local_id"]
        observed = item.pop("artifact_sha256")
        if key not in cells:
            cells[key] = (item, {observed})
        else:
            stored, observed_set = cells[key]
            if item != stored:
                raise ValueError("Conflicting local reference")
            observed_set.add(observed)
    if count == 0:
        raise ValueError("Empty batch")
    # Canonical ordering for snapshot replay; no user-controlled text fields reintroduced.
    refs = [dict(item, artifact_sha256s=sorted(artifacts)) for _, (item, artifacts) in sorted(cells.items())]
    frame = {"schema_version": 1, "generation": generation, "content": _json(refs)}
    encoded = _json(frame).encode("ascii")
    if len(encoded) > MAX_SNAPSHOT_BYTES:
        raise ValueError("Oversized snapshot")
    return encoded


def publish(records, generation, executable: Path, destination: Path):
    # No CLI operation occurs until the entire batch has been projected and validated.
    encoded = encode_batch(records, generation)
    completed = subprocess.run([executable, destination], input=encoded,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
    if completed.returncode != 0:
        raise RuntimeError(f"Snapshot CLI rejected or failed: {completed.returncode}")
    return encoded
