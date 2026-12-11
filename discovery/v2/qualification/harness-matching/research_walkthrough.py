"""One runnable fixture: two searches, independent local classifications, one next step."""
from hashlib import sha256

from research_brief import render_brief
from research_coverage import load_fixture, run_trial
from research_screening import (SearchBatch, Screening, candidate_view, make_screened_brief,
                                render_screening, view_id)
from research_screening_example import inputs
from source_anchor import Anchor, Snapshot

# Separate from query construction and ranking. These are fixture observations,
# not model conclusions, a permissions system or a decision archive.
POSITIONS = {
    "a-regola": ("a-favore", None), "a-sinonimo": ("a-favore", None),
    "a-negativa": ("contrari", None), "a-estraneo": ("non-pertinente", "Aggiornamento software."),
    "a-vicino": ("non-pertinente", "Comunicazione sulle ferie."),
}
NEXT_STEP = "Cercare attestazioni di ricezione o mancata ricezione, anche con termini diversi."


def walkthrough(strategy, cap=None, budget=8192):
    if strategy not in ("baseline", "expanded") or cap not in (2, 4, None):
        raise ValueError("invalid demo mode")
    corpus = load_fixture()
    result = run_trial(corpus)["decorrenza"][strategy][cap]
    f = inputs()
    state, scope, question = (f[k] for k in ("state", "scope", "question"))
    p = state.project
    hits = tuple(result["found"])
    local = {k: f[k] for k in ("records", "associations", "allowed", "snapshots")}
    local["associations"][(p, state.active)] = hits
    for rid in hits:
        raw = corpus["documents"][rid].encode()
        local["allowed"][(p, rid)] = Anchor(p, rid, "v1", sha256(raw).hexdigest(), 0, len(raw))
        local["snapshots"][(p, rid)] = Snapshot(p, rid, "v1", "utf8-file", raw)
    batch = SearchBatch(scope, question, strategy, hits, result["truncated"])
    view, status = candidate_view(state, batch, **local)
    if view is None:
        return None, status
    classification = dict((rid, POSITIONS[rid]) for rid in hits if rid in POSITIONS)
    return make_screened_brief(state, scope, question, batch, Screening(view_id(view), classification),
                               (NEXT_STEP,), budget=budget, **local)


if __name__ == "__main__":
    for strategy in ("baseline", "expanded"):
        packet, status = walkthrough(strategy)
        if packet is None:
            raise SystemExit(status)
        print(f"=== {'Ricerca letterale' if strategy == 'baseline' else 'Ricerca estesa'} ===")
        print(render_brief(packet) + render_screening(packet))
