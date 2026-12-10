"""One read-only review dossier for a single synthetic practice snapshot."""
from dataclasses import dataclass
from hashlib import sha256

from citation_wording import QuoteClaim, render_quote
from context_budget import ref
from docx_package_example import package
from docx_package_probe import assess_package
from specialist_review import ReviewScope, render_opinions
from specialist_review_example import example
from work_branch import WorkState


@dataclass(frozen=True)
class ReviewJob:
    scope: ReviewScope
    document_sha256: str
    paragraph: int
    citation_source: str


def render_dossier(job, document, *, state, assignments, first, second, records,
                   associations, allowed, snapshots):
    """The job, state and catalogs are trusted local fixture data."""
    if type(job) is not ReviewJob or type(job.scope) is not ReviewScope or type(state) is not WorkState:
        raise ValueError("invalid review job")
    s = job.scope
    if (type(s.selection) is not int or type(state.selection_version) is not int
            or s.selection < 0
            or (s.project, s.draft, s.selection) != (state.project, state.active, state.selection_version)):
        raise ValueError("review job not current")
    if type(document) is not bytes or not 1 <= len(document) <= 65536:
        raise ValueError("invalid draft package")
    digest = sha256(document).hexdigest()
    if type(job.document_sha256) is not str or digest != job.document_sha256:
        raise ValueError("draft package changed")
    common = dict(state=state, records=records, associations=associations,
                  allowed=allowed, snapshots=snapshots)
    opinions = render_opinions(scope=s, assignments=assignments, first=first, second=second, **common)
    source = ref(job.citation_source)
    if source not in first.source_ids and source not in second.source_ids:
        raise ValueError("citation not addressed in this review")
    claim = QuoteClaim(s.project, state.root, s.draft, s.selection, source, "")
    quotes = []
    for view in ("before", "after"):
        result = assess_package(document, paragraph=job.paragraph, view=view, claim=claim, **common)
        if result.status == "source-unverifiable":
            raise ValueError("review citation unavailable")
        quotes.append(result)
    if (quotes[0].source, quotes[0].document, quotes[0].revision, quotes[0].passage) != (
            quotes[1].source, quotes[1].document, quotes[1].revision, quotes[1].passage):
        raise ValueError("review source changed between views")
    revision = ref(state.procedure_revision)
    ids = ", ".join(ref(i) for i in state.approved_decisions)
    return (
        "Dossier di collaudo: pratica fittizia\n"
        "Stato della bozza: non approvata\n"
        f"Progetto: {s.project} | Incarico: {s.task} | Revisione: {s.revision}\n"
        f"Bozza: {s.draft} | Selezione: {s.selection} | Paragrafo: {job.paragraph + 1}\n"
        f"Procedura vigente: {revision}\n"
        f"Decisioni già approvate: {ids or '(nessuna)'}\n\n"
        "Citazione prima delle revisioni\n"
        + render_quote(quotes[0]) + "\n"
        "Citazione nella versione che include le revisioni\n"
        + render_quote(quotes[1]) + "\n"
        + opinions)


def demo_inputs():
    payload = package()
    fixture = example()
    scope = fixture.pop("scope")
    return {"job": ReviewJob(scope, sha256(payload).hexdigest(), 1, "verbale"),
            "document": payload, **fixture}


def dossier_demo():
    return render_dossier(**demo_inputs())


if __name__ == "__main__":
    print(dossier_demo(), end="")
