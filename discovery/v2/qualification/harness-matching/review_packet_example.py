"""Render only a built-in synthetic example. No file or provider input."""
from hashlib import sha256
from review_packet import Proposal, render
from source_anchor import Anchor, Snapshot
from work_branch import Draft, WorkState


def example():
    project = "demo-pratica"
    state = WorkState(project, "consegna", "richiesta-a", 3, "raccolta-v2", ("conserva-originale",))
    records = {
        (project, "consegna"): Draft(project, None, "Documentazione sintetica"),
        (project, "richiesta-a"): Draft(project, "consegna", "Bozza di richiesta"),
        (project, "richiesta-b"): Draft(project, "consegna", "Ipotesi alternativa"),
    }
    text = "Il verbale di consegna non reca l’elenco degli allegati.".encode()
    key = project, "verbale-demo"
    snapshots = {key: Snapshot(*key, "v2", "utf8-file", text)}
    allowed = {(project, "riga-verbale"): Anchor(*key, "v2", sha256(text).hexdigest(), 0, len(text))}
    links = {(project, "consegna"): ("riga-verbale",),
             (project, "richiesta-b"): ("appunto-alternativo",)}
    proposal = Proposal(project, state.root, state.active, state.selection_version,
                        state.procedure_revision, state.approved_decisions,
                        "Chiedere l’elenco degli allegati prima di chiudere la checklist.",
                        ("riga-verbale", "appunto-alternativo"))
    return render(state, proposal, records, links, allowed, snapshots)


if __name__ == "__main__":
    print(example(), end="")
