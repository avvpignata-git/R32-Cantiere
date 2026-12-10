"""Initial read-only preview of an instruction to correct the reviewed draft."""
from dataclasses import dataclass

from review_choice_probe import verify_choice


@dataclass(frozen=True)
class CorrectionHandoff:
    project: str
    draft: str
    document_sha256: str
    instruction: str


def plan_correction(inputs, reviewer, registry, response):
    receipt = verify_choice(inputs, reviewer, registry, response)
    if receipt.choice != "return-for-edit":
        return None
    s = receipt.binding.scope
    return CorrectionHandoff(s.project, s.draft, receipt.binding.document_sha256,
                             "Ricontrolla la citazione nella prossima proposta.")
