"""Initial read-only preview of an explicitly proposed procedure change."""
from dataclasses import dataclass
from difflib import unified_diff


@dataclass(frozen=True)
class Procedure:
    identifier: str
    revision: str
    text: str


def preview(baseline, *, expected_revision, proposed_text):
    if expected_revision != baseline.revision:
        raise ValueError("procedure revision changed")
    if (type(proposed_text) is not str or not 1 <= len(proposed_text.encode()) <= 8192
            or not 1 <= len(baseline.text.encode()) <= 8192):
        raise ValueError("invalid bounded procedure text")
    return "Proposta non applicata\n" + "\n".join(unified_diff(
        baseline.text.splitlines(), proposed_text.splitlines(),
        fromfile="procedura-vigente", tofile="proposta", lineterm="")) + "\n"
