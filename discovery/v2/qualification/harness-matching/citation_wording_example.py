from dataclasses import replace
from citation_wording import QuoteClaim, assess_quote, render_quote
from specialist_review_example import example

if __name__ == "__main__":
    f = example()
    args = [f[k] for k in ("state", "records", "associations", "allowed", "snapshots")]
    s = f["state"]
    q = QuoteClaim(s.project, s.root, s.active, s.selection_version, "verbale",
                   "Nel verbale manca la data della comunicazione.")
    for label, proposed in (("LETTERALE", q), ("PARAFRASI", replace(
            q, proposed="La data della comunicazione non è riportata.")),
            ("FONTE NON VERIFICABILE", replace(q, source="altra-bozza"))):
        print(label)
        print(render_quote(assess_quote(*args, proposed)))
