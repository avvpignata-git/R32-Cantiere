"""One fictional cycle from returning a draft to reviewing an independent revision."""
from dataclasses import dataclass, replace
from hashlib import sha256

from citation_wording import QuoteClaim
from context_budget import ref
from correction_handoff import plan_correction
from correction_handoff_example import control_inputs
from docx_package_example import PLAIN, package
from docx_package_probe import assess_package
from review_dossier_demo import render_dossier


@dataclass(frozen=True)
class Rehearsal:
    old_review: str
    new_review: str
    old_sha256: str
    new_sha256: str
    new_citation_statuses: tuple[str, str]
    approval: str = "not-approved"


def return_to_review(old, reviewer, writer, registry, response, *,
                     supplied, next_revision, opinions, snapshots=None):
    """Use a new fixture, not a document produced or modified by this code."""
    plan = plan_correction(old, reviewer, registry, response, writer=writer)
    if plan is None:
        raise ValueError("reviewer did not request correction")
    rev = ref(next_revision)
    if rev == plan.binding.scope.revision:
        raise ValueError("new review revision required")
    if type(supplied) is not bytes or not 1 <= len(supplied) <= 65536:
        raise ValueError("invalid new package")
    digest = sha256(supplied).hexdigest()
    if digest == plan.binding.document_sha256:
        raise ValueError("original draft cannot be submitted as a correction")
    if type(opinions) is not tuple or len(opinions) != 2:
        raise ValueError("two opinions required for the new review")
    scope = replace(plan.binding.scope, revision=rev)
    new = {**old, "document": supplied, "job": replace(
        old["job"], scope=scope, document_sha256=digest),
        "first": opinions[0], "second": opinions[1]}
    if snapshots is not None:
        new["snapshots"] = snapshots
    new_review = render_dossier(**new)
    state = new["state"]
    claim = QuoteClaim(scope.project, state.root, scope.draft, scope.selection, plan.source, "")
    common = {k: new[k] for k in ("state", "records", "associations", "allowed", "snapshots")}
    statuses = tuple(assess_package(supplied, paragraph=plan.paragraph, view=v,
                                    claim=claim, **common).status for v in ("before", "after"))
    if "source-unverifiable" in statuses:
        raise ValueError("new review source unavailable")
    return Rehearsal(render_dossier(**old), new_review, plan.binding.document_sha256,
                     digest, statuses), new


def demo_inputs():
    old, reviewer, writer, registry, response = control_inputs()
    scope = replace(response.binding.scope, revision="rev-3")
    first = replace(old["first"], scope=scope, position="support",
                    reason="La nuova versione riporta il passaggio senza cambiare la negazione.")
    second = replace(old["second"], scope=scope, position="object",
                     reason="La citazione ora coincide; resta da valutare il peso del passaggio.")
    return dict(old=old, reviewer=reviewer, writer=writer, registry=registry, response=response,
                supplied=package(body=PLAIN + PLAIN), next_revision="rev-3",
                opinions=(first, second))


if __name__ == "__main__":
    review, _ = return_to_review(**demo_inputs())
    print("PRIMA DELLA CORREZIONE")
    print(review.old_review)
    print("NUOVA VERSIONE, NUOVA REVISIONE")
    print(review.new_review, end="")
