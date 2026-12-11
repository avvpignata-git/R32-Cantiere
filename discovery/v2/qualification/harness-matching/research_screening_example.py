from hashlib import sha256

from research_brief import render_brief
from research_brief_example import fixture
from research_screening import (SearchBatch, Screening, candidate_view, make_screened_brief,
                                render_screening, view_id)
from source_anchor import Anchor, Snapshot


def inputs():
    f = fixture()
    state, scope, question = (f[k] for k in ("state", "scope", "question"))
    local = {k: f[k] for k in ("records", "associations", "allowed", "snapshots")}
    rid, doc = "prospetto-ferie", "ferie-demo"
    data = b"La comunicazione interna riguarda il prospetto ferie."
    key = (state.project, state.active)
    local["associations"][key] += (rid,)
    local["allowed"][(state.project, rid)] = Anchor(
        state.project, doc, "v1", sha256(data).hexdigest(), 0, len(data))
    local["snapshots"][(state.project, doc)] = Snapshot(state.project, doc, "v1", "utf8-file", data)
    batch = SearchBatch(scope, question, "ricerca-2", ("regola", "verbale", rid), 1)
    view, status = candidate_view(state, batch, **local)
    if view is None:
        raise ValueError(status)
    screening = Screening(view_id(view),
                          {"regola": ("a-favore", None), "verbale": ("contrari", None),
                           rid: ("non-pertinente", "Riguarda le ferie e non la comunicazione in esame.")})
    return dict(state=state, scope=scope, question=question, batch=batch, screening=screening,
                gaps=f["submission"].gaps, budget=f["budget"], **local)


if __name__ == "__main__":
    packet, status = make_screened_brief(**inputs())
    if packet is None:
        raise SystemExit(status)
    print(render_brief(packet) + render_screening(packet), end="")
