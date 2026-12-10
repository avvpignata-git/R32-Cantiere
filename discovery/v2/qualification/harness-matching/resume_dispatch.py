"""Read-only admission of a synthetic work snapshot to a simulated adapter."""
from dataclasses import dataclass

from branch_sources import context_for_draft
from context_budget import LAYERS, bounded_text, encoded, ref
from replay_demo import local_view
from work_branch import WorkState


@dataclass(frozen=True)
class ResumeSnapshot:
    state: WorkState
    revision: int
    task_revision: str
    next_step: str


@dataclass(frozen=True)
class ResumeRequest:
    project_id: str
    revision: int
    selection_version: int


@dataclass(frozen=True)
class DispatchOutcome:
    acknowledgement: object
    audit: dict


def _match(local, requested):
    if (type(local) is not ResumeSnapshot or type(local.state) is not WorkState
            or type(requested) is not ResumeRequest):
        raise ValueError("invalid dispatch snapshot or request")
    state = local.state
    for ident in (state.project, state.root, state.active, requested.project_id):
        ref(ident)
    if any(type(n) is not int or n < 0 for n in (
            local.revision, requested.revision,
            state.selection_version, requested.selection_version)):
        raise ValueError("invalid project or selection revision")
    if (requested.project_id, requested.revision, requested.selection_version) != (
            state.project, local.revision, state.selection_version):
        raise ValueError("project snapshot changed")
    return state


def resume_dispatch(local, requested, *, records, associations, allowed, snapshots,
                    descriptions, rules, budget, adapter):
    """Project through the T16 path; only successful admissions call the stub."""
    state = _match(local, requested)
    if (type(state.approved_decisions) is not tuple
            or not 1 <= len(state.approved_decisions) <= 16):
        raise ValueError("invalid decisions")
    decisions = tuple(ref(item) for item in state.approved_decisions)
    if len(set(decisions)) != len(decisions):
        raise ValueError("ambiguous decisions")
    local_layers = set(LAYERS) - {"current_task", "evidence_refs"}
    if type(rules) is not dict or set(rules) != local_layers:
        raise ValueError("expected five rule/context layers")
    step = bounded_text(local.next_step)
    projection, audit = context_for_draft(
        state, records, associations, allowed, snapshots, descriptions, {
            **rules,
            "current_task": {
                "scope": state.project,
                "revision": ref(local.task_revision),
                "text": encoded({
                    "approved_decisions": decisions,
                    "procedure_revision": ref(state.procedure_revision),
                    "next_step": step,
                }).decode("utf-8"),
            },
        }, budget)
    if projection is None:
        raise ValueError("mandatory context exceeds budget")
    wire = encoded(projection)
    binding = local_view(projection, state)
    return DispatchOutcome(adapter(wire), {**audit, "view_sha256": binding})
