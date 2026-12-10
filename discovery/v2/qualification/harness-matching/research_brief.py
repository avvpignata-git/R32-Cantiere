"""Initial read-only research brief with contrary evidence and explicit gaps."""
from dataclasses import dataclass

from branch_sources import read_for_active_draft
from context_budget import bounded_text, ref


@dataclass(frozen=True)
class Finding:
    reference: str
    stance: str


def research_brief(state, records, associations, allowed, snapshots, findings, gaps):
    """Positions and open questions are supplied by the local synthetic fixture."""
    out = {"a-favore": [], "contrari": [], "lacune": tuple(bounded_text(x) for x in gaps)}
    for finding in findings:
        if finding.stance not in ("a-favore", "contrari"):
            raise ValueError("unknown source position")
        rid = ref(finding.reference)
        passage = read_for_active_draft(state, records, associations, allowed, snapshots, rid)
        out[finding.stance].append((rid, passage))
    return out
