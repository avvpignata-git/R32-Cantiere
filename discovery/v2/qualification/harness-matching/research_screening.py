"""Relate a research sheet to the exact candidate view, without saving history."""
from dataclasses import asdict, dataclass
from hashlib import sha256

from branch_sources import linked_ids
from context_budget import encoded, ref
from research_brief import Finding, ResearchInput, research_brief, text_field
from review_packet import one_line
from source_anchor import resolve
from specialist_review import ReviewScope
from work_branch import WorkState


@dataclass(frozen=True)
class SearchBatch:
    scope: ReviewScope
    question: str
    run: str
    hits: tuple[str, ...]
    hidden_hits: int


@dataclass(frozen=True)
class Screening:
    view: str
    choices: dict   # references -> (classification, optional exclusion reason)


def candidate_view(state, batch, *, records, associations, allowed, snapshots):
    if (type(state) is not WorkState or type(batch) is not SearchBatch
            or type(batch.scope) is not ReviewScope or type(batch.scope.selection) is not int
            or type(state.selection_version) is not int or batch.scope.selection < 0
            or (batch.scope.project, batch.scope.draft, batch.scope.selection)
            != (state.project, state.active, state.selection_version)):
        raise ValueError("search batch does not belong to active draft")
    for value in (batch.scope.project, batch.scope.task, batch.scope.revision,
                  batch.scope.draft, state.root, batch.run):
        ref(value)
    text_field(batch.question)
    if (type(batch.hits) is not tuple or len(batch.hits) > 32
            or type(batch.hidden_hits) is not int or not 0 <= batch.hidden_hits <= 1_000_000):
        raise ValueError("invalid candidate list")
    hits = tuple(ref(item) for item in batch.hits)
    if len(set(hits)) != len(hits):
        raise ValueError("duplicate candidate")
    linked = linked_ids(state, records, associations)
    rows = []
    for rid in hits:
        try:
            if rid not in linked:
                raise ValueError()
            passage = resolve(state.project, allowed, snapshots, rid)
            anchor = allowed[(state.project, rid)]
            for value in (anchor.document, anchor.revision):
                if len(text_field(value).encode("utf-8")) > 128:
                    raise ValueError()
        except (ValueError, KeyError, TypeError):
            return None, "fonte-non-verificabile"
        rows.append({"riferimento": rid, "versione-fonte": asdict(anchor), "estratto": passage})
    return {"radice": state.root, "ricerca": asdict(batch), "candidati": rows}, "lista-pronta"


def view_id(view):
    return sha256(encoded(view)).hexdigest()


def make_screened_brief(state, scope, question, batch, screening, gaps, *, budget, **local):
    if (type(batch) is not SearchBatch or type(scope) is not ReviewScope
            or type(scope.selection) is not int or batch.scope != scope
            or text_field(question) != batch.question):
        raise ValueError("search does not match local assignment")
    current, status = candidate_view(state, batch, **local)
    if current is None:
        return None, status
    if type(screening) is not Screening or screening.view != view_id(current):
        return None, "lista-cambiata"
    hits = batch.hits
    choices = screening.choices
    if type(choices) is not dict or set(choices) - set(hits):
        raise ValueError("classifications outside the current list")
    if set(hits) - set(choices):
        return None, "candidati-da-esaminare"
    findings, excluded = [], []
    for rid in hits:
        value = choices[rid]
        if (type(value) is not tuple or len(value) != 2 or type(value[0]) is not str
                or value[0] not in ("a-favore", "contrari", "non-pertinente")):
            raise ValueError("invalid classification")
        label, reason = value
        if label == "non-pertinente":
            if len(text_field(reason).encode("utf-8")) > 512:
                raise ValueError("exclusion reason too long")
            excluded.append({"riferimento": rid, "motivo": reason})
        elif reason is not None:
            raise ValueError("exclusion reason requires an excluded source")
        else:
            findings.append(Finding(rid, label))
    submission = ResearchInput(scope, question, tuple(findings), gaps)
    packet, status = research_brief(state, scope, question, submission, budget=budget, **local)
    if packet is None:
        return None, status
    packet["esame-campione"] = {
        "ricerca": batch.run, "esaminati": len(hits), "scarti": excluded,
        "fuori-dalla-lista": batch.hidden_hits,
    }
    if len(encoded(packet)) > budget:
        return None, "scheda-integrale-fuori-budget"
    return packet, "scheda-pronta"


def render_screening(packet):
    section = packet["esame-campione"]
    lines = [f"Risultati esaminati: {section['esaminati']}.",
             f"Risultati restituiti dalla ricerca ma non mostrati: {section['fuori-dalla-lista']}."]
    for row in section["scarti"]:
        lines.append(f"  Non pertinente: {row['riferimento']}: {one_line(row['motivo'])}")
    return "\n".join(lines) + "\n"
