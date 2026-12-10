"""Read-only draft lineage and selection; approval is a separate operation."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Draft:
    project: str
    parent: str | None
    text: str


@dataclass(frozen=True)
class WorkState:
    project: str
    root: str
    active: str
    selection_version: int
    procedure_revision: str
    approved_decisions: tuple[str, ...]


def _identifier(value):
    return type(value) is str and 0 < len(value) <= 128


def lineage(project, records, tip):
    ordered, seen = [], set()
    if not _identifier(project) or not _identifier(tip):
        raise ValueError("invalid project or draft")
    while tip is not None:
        if not _identifier(tip) or tip in seen or len(seen) == 128:
            raise ValueError("invalid draft ancestry")
        draft = records.get((project, tip))
        if type(draft) is not Draft or draft.project != project:
            raise ValueError("draft unavailable in project")
        seen.add(tip)
        ordered.append((tip, draft))
        tip = draft.parent
    return tuple(reversed(ordered))


def select_draft(state, records, *, expected_version, target):
    """Plan a local selection; no model dispatch, authorization or state write."""
    if (type(expected_version) is not int or expected_version < 0
            or type(state.selection_version) is not int
            or expected_version != state.selection_version):
        raise ValueError("stale draft selection")
    current = lineage(state.project, records, state.active)
    candidate = lineage(state.project, records, target)
    if current[0][0] != state.root or candidate[0][0] != state.root:
        raise ValueError("draft does not belong to this work tree")
    if target == state.active:
        return state
    return replace(state, active=target, selection_version=expected_version + 1)
