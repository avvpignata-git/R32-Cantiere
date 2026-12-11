import unittest
from dataclasses import replace

from research_brief import research_brief
from research_brief_example import fixture
from research_screening import screen_hits


class ResearchScreeningTests(unittest.TestCase):
    def test_uncategorized_hit_stays_pending_and_cannot_turn_into_adverse(self):
        hits = ("regola", "verbale")
        self.assertEqual(screen_hits(hits, {"regola": "a-favore"}),
                         (None, "candidati-da-esaminare"))
        findings, status = screen_hits(hits, {"regola": "a-favore", "verbale": "contrari"})
        self.assertEqual(status, "riscontri-classificati")
        f = fixture()
        packet, _ = research_brief(**{**f, "submission": replace(f["submission"], findings=findings)})
        self.assertEqual(packet["contrari"][0]["riferimento"], "verbale")
