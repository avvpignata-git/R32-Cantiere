"""Read-only assessment of the exact wording of a scoped proposed quotation."""
from dataclasses import dataclass

from branch_sources import read_for_active_draft
from context_budget import bounded_text, ref
from review_packet import one_line
from work_branch import WorkState


@dataclass(frozen=True)
class QuoteClaim:
    project: str
    root: str
    draft: str
    selection: int
    source: str
    proposed: str


@dataclass(frozen=True)
class QuoteReview:
    status: str
    source: str | None = None
    document: str | None = None
    revision: str | None = None
    proposed: str | None = None
    passage: str | None = None


def assess_quote(state, records, associations, allowed, snapshots, claim):
    """Match the whole approved range exactly, never infer what the words mean."""
    if (type(state) is not WorkState or type(claim) is not QuoteClaim
            or type(claim.selection) is not int or type(state.selection_version) is not int
            or claim.selection < 0
            or (claim.project, claim.root, claim.draft, claim.selection)
            != (state.project, state.root, state.active, state.selection_version)):
        raise ValueError("claim does not belong to current work view")
    if type(claim.proposed) is not str:
        raise ValueError("invalid proposed quotation")
    proposed = bounded_text(claim.proposed)
    rid = ref(claim.source)
    try:
        actual = read_for_active_draft(state, records, associations, allowed, snapshots, rid)
        anchor = allowed[(state.project, rid)]
        for field in (anchor.document, anchor.revision):
            if type(field) is not str or not 1 <= len(field.encode("utf-8")) <= 128:
                raise ValueError("invalid source metadata")
    except (ValueError, KeyError):
        return QuoteReview("source-unverifiable")
    return QuoteReview("exact" if actual == proposed else "not-identical",
                       rid, anchor.document, anchor.revision, proposed, actual)


def render_quote(result):
    headers = {
        "source-unverifiable": "Fonte non verificabile: non presentare come citazione letterale.",
        "not-identical": "Testo non identico: non presentare come citazione letterale.",
        "exact": "Testo identico all’intero estratto verificato.",
    }
    out = [headers[result.status]]
    if result.status != "source-unverifiable":
        out.extend([
            f"Fonte {one_line(result.source)} [documento {one_line(result.document)}, "
            f"revisione {one_line(result.revision)}]",
            f"Testo proposto: {one_line(result.proposed)}",
            f"Passaggio della fonte: {one_line(result.passage)}",
        ])
    return "\n".join(out) + "\n"
