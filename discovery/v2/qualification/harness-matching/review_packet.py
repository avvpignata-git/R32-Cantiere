"""Initial read-only review packet for a proposal over one synthetic draft."""
from dataclasses import dataclass
import unicodedata

from branch_sources import read_for_active_draft


@dataclass(frozen=True)
class Proposal:
    project: str
    root: str
    active: str
    version: int
    summary: str
    source_ids: tuple[str, ...]


def one_line(text):
    return "".join(c if not unicodedata.category(c).startswith("C")
                   and c not in "\u2028\u2029" else f"\\u{{{ord(c):x}}}" for c in text)


def render(state, proposal, records, associations, allowed, snapshots):
    if (proposal.project, proposal.root, proposal.active, proposal.version) != (
            state.project, state.root, state.active, state.selection_version):
        raise ValueError("proposal does not belong to the current work view")
    if (type(proposal.summary) is not str or not 1 <= len(proposal.summary.encode()) <= 4096
            or type(proposal.source_ids) is not tuple or len(proposal.source_ids) > 16):
        raise ValueError("invalid proposal")
    verified, missing = [], 0
    for reference in proposal.source_ids:
        try:
            quote = read_for_active_draft(state, records, associations, allowed, snapshots, reference)
        except ValueError:
            missing += 1
            continue
        verified.append(f"  {one_line(reference)}: {one_line(quote)}")
    approved = ", ".join(one_line(value) for value in state.approved_decisions)
    lines = ["Scheda di revisione (sola lettura)", "Stato: proposta non approvata",
             f"Bozza: {one_line(state.active)} · revisione: {state.selection_version}",
             f"Procedura vigente: {one_line(state.procedure_revision)}",
             f"Decisioni già approvate: {approved or '(nessuna)'}",
             f"Proposta: {one_line(proposal.summary)}", "Estratti verificati:"]
    lines.extend(verified)
    lines.append(f"Riferimenti non disponibili: {missing}")
    return "\n".join(lines) + "\n"
