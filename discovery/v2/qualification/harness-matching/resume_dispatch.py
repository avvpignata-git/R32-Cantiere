"""Initial dispatch gate against one trusted synthetic snapshot; no I/O."""
from dataclasses import dataclass

from context_budget import ref


@dataclass(frozen=True)
class ResumeSnapshot:
    project_id: str
    revision: int


def resume_dispatch(local, *, project_id, revision, build_context, adapter):
    """Call neither context builder nor adapter for a stale or foreign request."""
    for ident in (local.project_id, project_id):
        ref(ident)
    if any(type(n) is not int or n < 0 for n in (local.revision, revision)):
        raise ValueError("invalid project revision")
    if (project_id, revision) != (local.project_id, local.revision):
        raise ValueError("project snapshot changed")
    packet = build_context()
    if type(packet) is not dict or packet.get("project") != local.project_id:
        raise ValueError("local context unavailable")
    return adapter(packet)
