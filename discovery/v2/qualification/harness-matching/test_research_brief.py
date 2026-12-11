import unittest
from dataclasses import replace

from context_budget import encoded
from research_brief import Finding, render_brief, research_brief
from research_brief_example import fixture


class ResearchBriefTests(unittest.TestCase):
    def setUp(self):
        self.f = fixture()
        self.s = self.f["submission"]

    def test_support_counter_evidence_and_unresolved_question_stay_separate(self):
        packet, status = research_brief(**self.f)
        self.assertEqual(status, "scheda-pronta")
        self.assertEqual(packet["quesito"], self.f["question"])
        self.assertEqual(packet["a-favore"][0]["riferimento"], "regola")
        adverse = packet["contrari"][0]
        self.assertEqual((adverse["documento"], adverse["revisione"]), ("verbale-demo", "v1"))
        self.assertIn("manca la data", adverse["estratto"])
        self.assertEqual(packet["lacune"], ["Cercare una ricevuta con data verificabile."])
        self.assertIn("copertura e conclusioni non verificate", render_brief(packet))

    def test_wrong_project_draft_selection_task_revision_or_question_is_refused(self):
        for key, value in (("project", "b"), ("draft", "bozza-b"), ("selection", 2),
                           ("task", "altro"), ("revision", "rev-1")):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "assignment"):
                research_brief(**{**self.f, "submission": replace(
                    self.s, scope=replace(self.s.scope, **{key: value}))})
        with self.assertRaisesRegex(ValueError, "assignment"):
            research_brief(**{**self.f, "submission": replace(self.s, question="Altro quesito")})
        with self.assertRaisesRegex(ValueError, "view changed"):
            research_brief(**{**self.f, "state": replace(self.f["state"], selection_version=4)})

    def test_foreign_unapproved_or_stale_source_returns_no_id_or_excerpt(self):
        foreign = replace(self.s, findings=(self.s.findings[0], Finding("altra-bozza", "contrari")))
        missing = dict(self.f["allowed"])
        del missing[("demo-a", "verbale")]
        changed = dict(self.f["snapshots"])
        key = ("demo-a", "verbale-demo")
        changed[key] = replace(changed[key], data=b"TESTO NON VERIFICATO")
        for mutation in ({"submission": foreign}, {"allowed": missing}, {"snapshots": changed}):
            with self.subTest(mutation=tuple(mutation)):
                self.assertEqual(research_brief(**{**self.f, **mutation}),
                                 (None, "fonte-non-verificabile"))

    def test_no_adverse_supplied_distinct_from_adverse_unavailable(self):
        packet, _ = research_brief(**{**self.f, "submission": replace(
            self.s, findings=self.s.findings[:1])})
        self.assertEqual(packet["stato-contrari"], "nessun-contrario-fornito")
        self.assertIn("Nessuna fonte fornita", render_brief(packet))
        self.assertIn("copertura e conclusioni non verificate", render_brief(packet))

    def test_serialized_byte_budget_is_all_or_none(self):
        packet, _ = research_brief(**self.f)
        n = len(encoded(packet))
        self.assertEqual(research_brief(**{**self.f, "budget": n}), (packet, "scheda-pronta"))
        self.assertEqual(research_brief(**{**self.f, "budget": n - 1}),
                         (None, "scheda-integrale-fuori-budget"))

    def test_duplicate_reference_and_unbounded_input_refused(self):
        cases = (replace(self.s, findings=(self.s.findings[0],) * 2),
                 replace(self.s, findings=(Finding("regola", "guess"),)),
                 replace(self.s, gaps=("x",) * 9),
                 replace(self.s, gaps=("   ",)))
        for submission in cases:
            with self.assertRaises(ValueError):
                research_brief(**{**self.f, "submission": submission})


if __name__ == "__main__":
    unittest.main()
