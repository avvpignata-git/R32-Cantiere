import unittest
from dataclasses import replace
from hashlib import sha256

from context_budget import encoded
from research_screening import candidate_view, make_screened_brief, render_screening, view_id
from research_screening_example import inputs


class ResearchScreeningTests(unittest.TestCase):
    def setUp(self):
        self.f = inputs()
        self.s = self.f["screening"]
        self.b = self.f["batch"]

    def test_uncategorized_hit_stays_pending_and_cannot_turn_into_adverse(self):
        incomplete = replace(self.s, choices={"regola": ("a-favore", None)})
        self.assertEqual(make_screened_brief(**{**self.f, "screening": incomplete}),
                         (None, "candidati-da-esaminare"))

    def test_full_sheet_keeps_truncation_and_exclusion_separate_from_adverse(self):
        packet, status = make_screened_brief(**self.f)
        self.assertEqual(status, "scheda-pronta")
        self.assertEqual([x["riferimento"] for x in packet["contrari"]], ["verbale"])
        self.assertEqual(packet["esame-campione"]["scarti"][0]["riferimento"], "prospetto-ferie")
        self.assertIn("non mostrati: 1", render_screening(packet))
        n = len(encoded(packet))
        self.assertEqual(make_screened_brief(**{**self.f, "budget": n}), (packet, status))
        self.assertEqual(make_screened_brief(**{**self.f, "budget": n - 1}),
                         (None, "scheda-integrale-fuori-budget"))

    def test_different_run_order_or_truncation_invalidates_previous_sheet(self):
        for changes in ({"run": "ricerca-3"}, {"hidden_hits": 0},
                        {"hits": self.b.hits[::-1]}, {"hits": self.b.hits[:-1]}):
            with self.subTest(changes=changes):
                self.assertEqual(make_screened_brief(**{**self.f, "batch": replace(self.b, **changes)}),
                                 (None, "lista-cambiata"))

    def test_wrong_assignment_is_not_accepted(self):
        for changes in ({"question": "Altro quesito"}, {"scope": replace(self.b.scope, revision="rev-1")},
                        {"scope": replace(self.b.scope, task="altro")}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "assignment"):
                make_screened_brief(**{**self.f, "batch": replace(self.b, **changes)})

    def test_same_id_with_new_source_bytes_changes_view(self):
        key = ("demo-a", "verbale-demo")
        source = self.f["snapshots"][key]
        raw = source.data + b" Nuova pagina."
        snaps = {**self.f["snapshots"], key: replace(source, data=raw)}
        self.assertEqual(make_screened_brief(**{**self.f, "snapshots": snaps}),
                         (None, "fonte-non-verificabile"))
        anchor_key = ("demo-a", "verbale")
        anchors = {**self.f["allowed"], anchor_key: replace(self.f["allowed"][anchor_key],
                                                          digest=sha256(raw).hexdigest())}
        self.assertEqual(make_screened_brief(**{**self.f, "snapshots": snaps, "allowed": anchors}),
                         (None, "lista-cambiata"))

    def test_exclusion_requires_reason_and_unknown_candidate_is_refused(self):
        for choices in ({**self.s.choices, "prospetto-ferie": ("non-pertinente", " ")},
                        {**self.s.choices, "altra-bozza": ("contrari", None)}):
            with self.subTest(choices=choices), self.assertRaises(ValueError):
                make_screened_brief(**{**self.f, "screening": replace(self.s, choices=choices)})

    def test_other_draft_has_no_candidate_view(self):
        b = replace(self.b, hits=("altra-bozza",))
        local = {k: self.f[k] for k in ("records", "associations", "allowed", "snapshots")}
        self.assertEqual(candidate_view(self.f["state"], b, **local), (None, "fonte-non-verificabile"))
