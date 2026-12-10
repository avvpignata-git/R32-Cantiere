"""Initial, read-only ancestry selection for alternative R33 drafts."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Draft:
    project: str
    parent: str | None
    text: str


def lineage(project, records, tip):
    ordered, seen = [], set()
    while tip is not None:
        if type(tip) is not str or tip in seen or len(seen) == 128:
            raise ValueError("invalid draft ancestry")
        draft = records.get((project, tip))
        if type(draft) is not Draft or draft.project != project:
            raise ValueError("draft unavailable in project")
        seen.add(tip)
        ordered.append((tip, draft))
        tip = draft.parent
    return tuple(reversed(ordered))
