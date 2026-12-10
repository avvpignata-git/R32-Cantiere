from hashlib import sha256

from source_anchor import Anchor, Snapshot
from specialist_review import Opinion, ReviewScope, render_opinions
from work_branch import Draft, WorkState


def example():
    p = "demo-a"
    state = WorkState(p, "radice", "bozza-a", 3, "proc-v1", ("decisione-vigente",))
    scope = ReviewScope(p, "controllo-fonte", "rev-2", "bozza-a", 3)
    records = {(p, k): Draft(p, parent, "Bozza sintetica") for k, parent in
               (("radice", None), ("bozza-a", "radice"), ("bozza-b", "radice"))}
    links = {(p, "radice"): ("regola",), (p, "bozza-a"): ("verbale",),
             (p, "bozza-b"): ("altra-bozza",)}
    allowed, snapshots = {}, {}
    samples = {
        "regola": "Il termine decorre dalla comunicazione.",
        "verbale": "Nel verbale manca la data della comunicazione.",
        "altra-bozza": "Riferimento estraneo alla bozza A.",
    }
    for source, passage in samples.items():
        raw = passage.encode()
        doc = source + "-demo"
        snapshots[(p, doc)] = Snapshot(p, doc, "v1", "utf8-file", raw)
        allowed[(p, source)] = Anchor(p, doc, "v1", sha256(raw).hexdigest(), 0, len(raw))
    first = Opinion(scope, "a", "support", "La regola individua il presupposto.",
                   ("regola",))
    second = Opinion(scope, "b", "object", "La data del presupposto non è in atti.",
                    ("verbale",))
    return dict(state=state, scope=scope, assignments={"a": "ricerca", "b": "revisione"},
                first=first, second=second, records=records, associations=links,
                allowed=allowed, snapshots=snapshots)


if __name__ == "__main__":
    print(render_opinions(**example()), end="")
