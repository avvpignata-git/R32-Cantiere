"""Experimental Frame-facing projection; never pass source-supplied free text through."""
from evidence_import import adapt, PIN

_HEX = frozenset("0123456789abcdef")

def ref(raw, source):
    item = adapt(raw, source)
    for field in ("r33_sha256", "input_sha256"):
        digest = item[field]
        if len(digest) != 64 or not set(digest) <= _HEX:
            raise ValueError("Invalid local digest")
    return {
        "local_id": "r33-" + item["r33_sha256"],
        "source": source,
        "reference_revision": PIN[source],
        "artifact_sha256": item["input_sha256"],
        "envelope_sha256": item["r33_sha256"],
        "trust": "untrusted",
        "source_id_verified": False,
    }
