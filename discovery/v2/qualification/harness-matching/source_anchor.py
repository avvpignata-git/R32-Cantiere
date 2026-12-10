"""Offline R33 source anchors over locally supplied UTF-8 snapshots."""
import hashlib
from dataclasses import dataclass

MAX_SNAPSHOT = 65536
MAX_PASSAGE = 4096


@dataclass(frozen=True)
class Snapshot:
    project: str
    document: str
    revision: str
    kind: str
    data: bytes


@dataclass(frozen=True)
class Anchor:
    project: str
    document: str
    revision: str
    digest: str
    start: int
    end: int


def exact_passage(source_bytes, expected_digest, start, end):
    if (type(source_bytes) is not bytes or len(source_bytes) > MAX_SNAPSHOT
            or type(start) is not int or type(end) is not int
            or not 0 <= start < end <= len(source_bytes)
            or end - start > MAX_PASSAGE
            or hashlib.sha256(source_bytes).hexdigest() != expected_digest):
        raise ValueError("anchor not valid for this source version")
    try:
        # Validate that the declared snapshot really is UTF-8, and that both
        # byte boundaries of the approved range are character boundaries.
        source_bytes.decode("utf-8")
        return source_bytes[start:end].decode("utf-8")
    except UnicodeError:
        raise ValueError("invalid UTF-8 snapshot or passage boundary") from None


def resolve(project, allowed, snapshots, request_id):
    """Use a project-scoped local catalog of allowed anchor IDs, not model paths."""
    if type(request_id) is not str or not 0 < len(request_id) <= 128:
        raise ValueError("invalid anchor ID")
    anchor = allowed.get((project, request_id))
    if type(anchor) is not Anchor or anchor.project != project:
        raise ValueError("anchor unavailable")
    snap = snapshots.get((project, anchor.document))
    if (type(snap) is not Snapshot or snap.kind != "utf8-file"
            or (snap.project, snap.document, snap.revision)
            != (project, anchor.document, anchor.revision)):
        raise ValueError("source version unavailable")
    return exact_passage(snap.data, anchor.digest, anchor.start, anchor.end)
