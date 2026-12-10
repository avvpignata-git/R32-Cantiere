"""First synthetic trial: two opinions in a human-review packet, no vote."""
from dataclasses import dataclass

from context_budget import bounded_text, ref


@dataclass(frozen=True)
class ReviewScope:
    project: str
    task: str
    revision: str


@dataclass(frozen=True)
class Opinion:
    scope: ReviewScope
    role: str
    position: str
    reason: str


def compare_opinions(scope, expected_roles, first, second):
    """Inputs come from local fixtures, never authenticate a role here."""
    for ident in (scope.project, scope.task, scope.revision, *expected_roles):
        ref(ident)
    if type(expected_roles) is not tuple or len(expected_roles) != 2 or len(set(expected_roles)) != 2:
        raise ValueError("two distinct local roles required")
    if (first.scope != scope or second.scope != scope
            or (first.role, second.role) != expected_roles):
        raise ValueError("opinion does not belong to this review")
    for item in (first, second):
        if item.position not in ("support", "object"):
            raise ValueError("invalid trial position")
        bounded_text(item.reason)
    return {
        "status": "needs-human-review",
        "disagreement": first.position != second.position,
        "opinions": (first, second),
    }
