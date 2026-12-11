"""Read-only, all-or-none brief over a curated synthetic source set."""
from dataclasses import dataclass

from branch_sources import linked_ids
from context_budget import MAX_BUDGET, bounded_text, encoded, ref
from review_packet import one_line
from source_anchor import resolve
from specialist_review import ReviewScope
from work_branch import WorkState


@dataclass(frozen=True)
class Finding:
    reference: str
    stance: str


@dataclass(frozen=True)
class ResearchInput:
    scope: ReviewScope
    question: str
    findings: tuple[Finding, ...]
    gaps: tuple[str, ...]


def text_field(value):
    if type(value) is not str or not value.strip():
        raise ValueError("invalid research text")
    return bounded_text(value)


def research_brief(state, scope, question, submission, *, records, associations,
                   allowed, snapshots, budget):
    """Use a trusted local scope and question; supplied stances are not inferred."""
    if type(state) is not WorkState or type(scope) is not ReviewScope:
        raise ValueError("invalid local research view")
    for value in (scope.project, scope.task, scope.revision, scope.draft, state.root):
        ref(value)
    if (type(scope.selection) is not int or type(state.selection_version) is not int
            or scope.selection < 0 or (scope.project, scope.draft, scope.selection)
            != (state.project, state.active, state.selection_version)):
        raise ValueError("local research view changed")
    question = text_field(question)
    if (type(submission) is not ResearchInput or type(submission.scope) is not ReviewScope
            or type(submission.scope.selection) is not int or submission.scope != scope
            or text_field(submission.question) != question):
        raise ValueError("submission does not match local research assignment")
    if type(budget) is not int or not 1 <= budget <= MAX_BUDGET:
        raise ValueError("invalid serialized byte budget")
    if (type(submission.findings) is not tuple or len(submission.findings) > 32
            or type(submission.gaps) is not tuple or len(submission.gaps) > 8):
        raise ValueError("invalid research input size")
    linked = linked_ids(state, records, associations)
    packet = {
        "progetto": scope.project, "incarico": scope.task, "revisione": scope.revision,
        "bozza": scope.draft, "selezione": scope.selection, "quesito": question,
        "a-favore": [], "contrari": [], "lacune": [text_field(x) for x in submission.gaps],
        "nota": "Fonti del campione; copertura e conclusioni non verificate.",
    }
    seen = set()
    for finding in submission.findings:
        if (type(finding) is not Finding or type(finding.stance) is not str
                or finding.stance not in ("a-favore", "contrari")):
            raise ValueError("invalid research position")
        rid = ref(finding.reference)
        if rid in seen:
            raise ValueError("duplicate research source")
        seen.add(rid)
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
        packet[finding.stance].append({
            "riferimento": rid, "documento": anchor.document, "revisione": anchor.revision,
            "byte-da": anchor.start, "byte-a-escluso": anchor.end, "estratto": passage,
        })
    packet["stato-contrari"] = ("presenti-nel-campione" if packet["contrari"]
                               else "nessun-contrario-fornito")
    if len(encoded(packet)) > budget:
        return None, "scheda-integrale-fuori-budget"
    return packet, "scheda-pronta"


def render_brief(packet):
    lines = ["Scheda di ricerca (sola lettura)",
             f"Progetto {packet['progetto']} | Bozza {packet['bozza']} | Selezione {packet['selezione']}",
             f"Incarico {packet['incarico']} | Revisione {packet['revisione']}",
             f"Quesito: {one_line(packet['quesito'])}"]
    for key, title in (("a-favore", "Fonti a favore"), ("contrari", "Fonti contrarie")):
        lines.append(title + ":")
        for r in packet[key]:
            lines.append(f"  {r['riferimento']} ({one_line(r['documento'])}, rev. "
                         f"{one_line(r['revisione'])}, byte [{r['byte-da']}, "
                         f"{r['byte-a-escluso']})): {one_line(r['estratto'])}")
        if not packet[key]:
            lines.append("  Nessuna fonte fornita per questa sezione.")
    lines.append("Verifiche aperte:")
    lines.extend(f"  {one_line(gap)}" for gap in packet["lacune"])
    if not packet["lacune"]:
        lines.append("  Nessuna verifica aperta indicata nel campione.")
    lines.append(packet["nota"])
    return "\n".join(lines) + "\n"
