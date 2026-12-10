"""Initial synthetic receipt for a human reviewing one exact dossier."""
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class ReviewChoice:
    dossier_sha256: str
    choice: str


def verify_choice(dossier, choice):
    """Validate a fixture receipt only; no approval, write, or process advance."""
    if (type(dossier) is not str or not dossier or type(choice) is not ReviewChoice
            or type(choice.choice) is not str or choice.choice not in ("return-for-edit", "continue-review")):
        raise ValueError("invalid review receipt")
    if sha256(dossier.encode("utf-8")).hexdigest() != choice.dossier_sha256:
        raise ValueError("review dossier changed")
    return choice.choice
