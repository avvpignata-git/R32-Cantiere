"""Read-only comparison of two locally assigned opinions for human review."""
from dataclasses import dataclass

from branch_sources import read_for_active_draft
from context_budget import bounded_text, ref
from review_packet import one_line
from work_branch import WorkState, lineage


@dataclass(frozen=True)
class ReviewScope:
    project: str
    task: str
    revision: str
    draft: str
    selection: int


@dataclass(frozen=True)
class Opinion:
    scope: ReviewScope
    slot: str
    position: str
    reason: str
    source_ids: tuple[str, ...]


def render_opinions(state, scope, assignments, first, second, *, records,
                    associations, allowed, snapshots):
    """The scope and ordered assignment map are trusted local fixture data."""
    if type(state) is not WorkState or type(scope) is not ReviewScope:
        raise ValueError("invalid review view")
    for value in (scope.project, scope.task, scope.revision, scope.draft, state.root):
        ref(value)
    if (type(scope.selection) is not int or type(state.selection_version) is not int
            or scope.selection < 0 or (scope.project, scope.draft, scope.selection)
            != (state.project, state.active, state.selection_version)):
        raise ValueError("review view changed")
    if type(assignments) is not dict or len(assignments) != 2:
        raise ValueError("two local assignments required")
    roles = tuple(ref(role) for role in assignments.values())
    if len(set(roles)) != 2:
        raise ValueError("two distinct local roles required")
    opinions = {}
    for opinion in (first, second):
        if (type(opinion) is not Opinion or type(opinion.scope) is not ReviewScope
                or type(opinion.scope.selection) is not int or opinion.scope != scope):
            raise ValueError("opinion does not belong to current review")
        slot = ref(opinion.slot)
        if slot not in assignments or slot in opinions:
            raise ValueError("opinion not assigned to a distinct local slot")
        if type(opinion.position) is not str or opinion.position not in ("support", "object"):
            raise ValueError("invalid position")
        if type(opinion.reason) is not str:
            raise ValueError("invalid reason")
        bounded_text(opinion.reason)
        if type(opinion.source_ids) is not tuple or not 1 <= len(opinion.source_ids) <= 4:
            raise ValueError("invalid number of source references")
        refs = tuple(ref(r) for r in opinion.source_ids)
        if len(set(refs)) != len(refs):
            raise ValueError("duplicate source reference")
        opinions[slot] = (opinion, refs)
    for slot in assignments:
        ref(slot)
    if lineage(state.project, records, state.active)[0][0] != state.root:
        raise ValueError("review tree unavailable")
    positions = [op.position for op, _ in opinions.values()]
    lines = [
        "Confronto fra specialisti (sola lettura)",
        "Stato: decisione umana necessaria",
        f"Progetto: {scope.project} | Bozza: {scope.draft} | Selezione: {scope.selection}",
        f"Incarico: {scope.task} | Revisione: {scope.revision}",
        "Pareri: divergenti" if positions[0] != positions[1] else "Pareri: concordi",
    ]
    for slot, role in assignments.items():
        opinion, refs = opinions[slot]
        label = "favorevole" if opinion.position == "support" else "contrario"
        lines.extend([f"Ruolo {role}: {label}", f"  Motivazione: {one_line(opinion.reason)}"])
        for rid in refs:
            try:
                quote = read_for_active_draft(state, records, associations, allowed, snapshots, rid)
                anchor = allowed[(state.project, rid)]
                for meta in (anchor.document, anchor.revision):
                    if type(meta) is not str or not 1 <= len(meta.encode("utf-8")) <= 128:
                        raise ValueError("invalid source metadata")
            except (ValueError, KeyError):
                raise ValueError("one or more opinion sources unavailable") from None
            lines.append(f"  Fonte {rid} [documento {one_line(anchor.document)}, "
                         f"revisione {one_line(anchor.revision)}]: {one_line(quote)}")
    return "\n".join(lines) + "\n"
