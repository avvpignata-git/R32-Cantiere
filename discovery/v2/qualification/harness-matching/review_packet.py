"""Read-only, human-facing review packet for one synthetic draft."""
from dataclasses import dataclass
import unicodedata

from branch_sources import read_for_active_draft
from context_budget import ref
from work_branch import lineage


@dataclass(frozen=True)
class Proposal:
    project: str
    root: str
    active: str
    version: int
    procedure_revision: str
    decision_ids: tuple[str, ...]
    summary: str
    source_ids: tuple[str, ...]


def one_line(text):
    return "".join(c if not unicodedata.category(c).startswith("C")
                   and c not in "\u2028\u2029" else f"\\u{{{ord(c):x}}}" for c in text)


def render(state, proposal, records, associations, allowed, snapshots):
    if (type(proposal) is not Proposal or type(proposal.version) is not int
            or proposal.version < 0 or
            (proposal.project, proposal.root, proposal.active, proposal.version,
             proposal.procedure_revision, proposal.decision_ids) !=
            (state.project, state.root, state.active, state.selection_version,
             state.procedure_revision, state.approved_decisions)):
        raise ValueError("proposal does not belong to the current work view")
    if any(not isinstance(value, str) or not 1 <= len(value) <= 128 for value in
           (state.project, state.root, state.active, state.procedure_revision)):
        raise ValueError("invalid view identity")
    path = lineage(state.project, records, state.active)
    if path[0][0] != state.root:
        raise ValueError("proposal tree is unavailable")
    if (type(state.approved_decisions) is not tuple or len(state.approved_decisions) > 16
            or type(proposal.summary) is not str or not 1 <= len(proposal.summary.encode()) <= 4096
            or type(proposal.source_ids) is not tuple or len(proposal.source_ids) > 16):
        raise ValueError("invalid proposal")
    refs = tuple(ref(item) for item in proposal.source_ids)
    decisions = tuple(ref(item) for item in state.approved_decisions)
    if len(set(refs)) != len(refs) or len(set(decisions)) != len(decisions):
        raise ValueError("duplicate identity")
    verified, missing = [], 0
    for reference in refs:
        try:
            quote = read_for_active_draft(state, records, associations, allowed, snapshots, reference)
            anchor = allowed[(state.project, reference)]
            for value in (anchor.document, anchor.revision):
                if not isinstance(value, str) or not 1 <= len(value) <= 128:
                    raise ValueError("invalid source metadata")
        except (ValueError, KeyError):
            missing += 1
            continue
        verified.append(f"  {reference} [documento {one_line(anchor.document)}, "
                        f"revisione {one_line(anchor.revision)}]: {one_line(quote)}")
    approved = ", ".join(decisions)
    lines = ["Scheda di revisione (sola lettura)", "Stato: proposta non approvata",
             f"Progetto: {one_line(state.project)}",
             f"Bozza: {one_line(state.active)} · revisione: {state.selection_version}",
             f"Procedura vigente: {one_line(state.procedure_revision)}",
             f"Decisioni già approvate: {approved or '(nessuna)'}",
             f"Proposta: {one_line(proposal.summary)}", "Estratti verificati:"]
    lines.extend(verified)
    if not verified:
        lines.append("  (nessun estratto verificato)")
    lines.append(f"Riferimenti non disponibili: {missing}")
    return "\n".join(lines) + "\n"
