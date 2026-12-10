"""Read-only local proposal to return one cited passage for correction."""
from dataclasses import dataclass

from citation_wording import QuoteClaim
from context_budget import ref
from docx_package_probe import assess_package
from review_choice_probe import ReviewBinding, verify_choice
from review_packet import one_line


@dataclass(frozen=True)
class CorrectionHandoff:
    binding: ReviewBinding
    writer: str
    paragraph: int
    source: str
    source_document: str
    source_revision: str
    source_passage: str
    differing_views: tuple[str, ...]


def plan_correction(inputs, reviewer, registry, response, *, writer):
    """Produce a proposal only, never dispatch or change the reviewed content."""
    receipt = verify_choice(inputs, reviewer, registry, response)
    if receipt.choice != "return-for-edit":
        return None
    s = receipt.binding.scope
    recipient = ref(writer)
    if (recipient == receipt.reviewer
            or registry.get((s.project, s.task, recipient)) != "writer"):
        raise ValueError("writer unavailable for this task")
    state, job = inputs["state"], inputs["job"]
    context = {k: inputs[k] for k in ("state", "records", "associations", "allowed", "snapshots")}
    claim = QuoteClaim(s.project, state.root, s.draft, s.selection, job.citation_source, "")
    quotes = {view: assess_package(inputs["document"], paragraph=job.paragraph,
                                   view=view, claim=claim, **context)
              for view in ("before", "after")}
    a, b = quotes.values()
    if (any(q.status == "source-unverifiable" for q in quotes.values())
            or (a.source, a.document, a.revision, a.passage)
            != (b.source, b.document, b.revision, b.passage)):
        raise ValueError("no coherent source for correction")
    differences = tuple(view for view, q in quotes.items() if q.status == "not-identical")
    if not differences:
        raise ValueError("no quotation discrepancy in this review")
    return CorrectionHandoff(receipt.binding, recipient, job.paragraph,
                             a.source, a.document, a.revision, a.passage, differences)


def explain_handoff(handoff):
    s = handoff.binding.scope
    labels = {"before": "prima delle revisioni", "after": "con le revisioni"}
    where = ", ".join(labels[view] for view in handoff.differing_views)
    return (
        "Proposta di consegna in correzione (non assegnata)\n"
        f"Pratica: {s.project} | Incarico: {s.task} | Revisione: {s.revision}\n"
        f"Bozza: {s.draft} | Paragrafo: {handoff.paragraph + 1} | Redattore di prova: {handoff.writer}\n"
        f"Testo non identico alla fonte: {where}.\n"
        f"Fonte {handoff.source} [documento {one_line(handoff.source_document)}, "
        f"revisione {one_line(handoff.source_revision)}]: {one_line(handoff.source_passage)}\n"
        "Ricontrollare il passaggio nella prossima proposta; è necessaria una nuova revisione.\n"
        "La bozza di partenza resta invariata e non approvata.\n")
