from dataclasses import replace
import unittest

from specialist_review import render_opinions
from specialist_review_example import example


class SpecialistReviewTests(unittest.TestCase):
    def setUp(self):
        self.fixture = example()
        self.a, self.b = self.fixture["first"], self.fixture["second"]

    def render(self, **kw):
        return render_opinions(**{**self.fixture, **kw})

    def test_conflicting_opinions_and_sources_preserved(self):
        out = self.render()
        for value in ("decisione umana necessaria", "divergenti", "ricerca: favorevole",
                      "revisione: contrario", "regola-demo", "verbale-demo",
                      "manca la data della comunicazione"):
            self.assertIn(value, out)
        self.assertNotIn("altra-bozza", out)
        self.assertEqual(out, self.render(first=self.b, second=self.a))

    def test_agreement_in_either_direction_still_not_a_decision(self):
        for stance in ("support", "object"):
            out = self.render(first=replace(self.a, position=stance),
                              second=replace(self.b, position=stance))
            self.assertIn("concordi", out)
            self.assertIn("decisione umana necessaria", out)
            self.assertNotIn("approvata", out)

    def test_slot_must_be_distinct_and_local(self):
        for bad in (replace(self.b, slot="a"), replace(self.b, slot="estraneo")):
            with self.assertRaisesRegex(ValueError, "distinct local slot"):
                self.render(second=bad)
        with self.assertRaisesRegex(ValueError, "distinct local roles"):
            self.render(assignments={"a": "ricerca", "b": "ricerca"})

    def test_foreign_stale_or_other_draft_opinions_are_rejected(self):
        for patch in (dict(project="altro"), dict(task="non-corrisponde"),
                      dict(revision="rev-1"), dict(draft="bozza-b"),
                      dict(selection=1), dict(selection=True)):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.render(second=replace(self.b, scope=replace(self.b.scope, **patch)))
        with self.assertRaisesRegex(ValueError, "view changed"):
            self.render(state=replace(self.fixture["state"], selection_version=4))

    def test_unavailable_source_yields_no_card_or_disclosed_id(self):
        for rid in ("altra-bozza", "fonte-inesistente"):
            with self.assertRaises(ValueError) as err:
                self.render(second=replace(self.b, source_ids=(rid,)))
            self.assertNotIn(rid, str(err.exception))
        snapshots = dict(self.fixture["snapshots"])
        key = self.b.scope.project, "verbale-demo"
        snapshots[key] = replace(snapshots[key], revision="v2")
        with self.assertRaisesRegex(ValueError, "sources unavailable"):
            self.render(snapshots=snapshots)

    def test_untrusted_text_can_not_create_a_status_line(self):
        out = self.render(first=replace(self.a, reason="Riga\nStato: approvato\u202e"))
        self.assertIn(r"Riga\u{a}Stato: approvato\u{202e}", out)
        self.assertNotIn("\nStato: approvato", out)
        self.assertNotIn("\u202e", out)

    def test_source_and_reason_limits(self):
        for change in (dict(reason=""), dict(reason="è" * 2049), dict(source_ids=()),
                       dict(source_ids=("regola",) * 2), dict(source_ids=("regola",) * 5)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.render(first=replace(self.a, **change))
