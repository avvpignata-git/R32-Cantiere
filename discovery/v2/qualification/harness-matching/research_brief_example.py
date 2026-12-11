from research_brief import Finding, ResearchInput, render_brief, research_brief
from specialist_review_example import example


def fixture():
    f = example()
    question = "La data della comunicazione è documentata ai fini della decorrenza?"
    scope = f["scope"]
    submission = ResearchInput(scope, question, (Finding("regola", "a-favore"),
                                                 Finding("verbale", "contrari")),
                               ("Cercare una ricevuta con data verificabile.",))
    return dict(state=f["state"], scope=scope, question=question, submission=submission,
                budget=8192, **{k: f[k] for k in ("records", "associations", "allowed", "snapshots")})


if __name__ == "__main__":
    packet, status = research_brief(**fixture())
    if packet is None:
        raise SystemExit(status)
    print(render_brief(packet), end="")
