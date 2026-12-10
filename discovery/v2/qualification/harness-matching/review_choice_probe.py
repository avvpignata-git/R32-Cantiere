"""Read-only validation of a synthetic human response to a review dossier."""
from dataclasses import dataclass
from hashlib import sha256
import re

from context_budget import ref
from review_dossier_demo import render_dossier
from specialist_review import ReviewScope

_SHA256 = re.compile(r"[0-9a-f]{64}")
_CHOICES = ("return-for-edit", "continue-review")


@dataclass(frozen=True)
class ReviewBinding:
    scope: ReviewScope
    root: str
    document_sha256: str
    dossier_sha256: str


@dataclass(frozen=True)
class ReviewChoice:
    binding: ReviewBinding
    choice: str


@dataclass(frozen=True)
class ReviewReceipt:
    binding: ReviewBinding
    reviewer: str
    choice: str


def current_binding(inputs):
    """Build the binding from the trusted snapshot rather than the reply."""
    dossier = render_dossier(**inputs)
    job = inputs["job"]
    return ReviewBinding(job.scope, ref(inputs["state"].root), job.document_sha256,
                         sha256(dossier.encode("utf-8")).hexdigest())


def verify_choice(inputs, reviewer, registry, candidate):
    """Check role, scope, revision and full content; take no action."""
    if type(reviewer) is not str:
        raise ValueError("reviewer unavailable")
    viewer = ref(reviewer)
    job = inputs["job"]
    # The caller supplies the reviewer identity and registry from a trusted local
    # fixture. No self-declared role or identity appears in a choice.
    if type(registry) is not dict or registry.get(
            (job.scope.project, job.scope.task, viewer)) != "human-reviewer":
        raise ValueError("reviewer unavailable for this task")
    if (type(candidate) is not ReviewChoice or type(candidate.choice) is not str
            or candidate.choice not in _CHOICES or type(candidate.binding) is not ReviewBinding):
        raise ValueError("invalid review response")
    bound = candidate.binding
    if (type(bound.scope) is not ReviewScope or type(bound.scope.selection) is not int
            or type(bound.root) is not str
            or not all(type(v) is str and _SHA256.fullmatch(v) for v in (
                    bound.document_sha256, bound.dossier_sha256))):
        raise ValueError("invalid review binding")
    if bound != current_binding(inputs):
        raise ValueError("review dossier, document or scope changed")
    return ReviewReceipt(bound, viewer, candidate.choice)


def explain(receipt):
    if type(receipt) is not ReviewReceipt or receipt.choice not in _CHOICES:
        raise ValueError("invalid simulated receipt")
    label = ("Rimanda in correzione" if receipt.choice == "return-for-edit"
             else "Prosegui la revisione")
    return f"Riscontro di prova: {label}.\nBozza non approvata; nessuna modifica applicata.\n"
