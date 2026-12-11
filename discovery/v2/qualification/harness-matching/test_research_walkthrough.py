"""Observe the effects of retrieval in the final synthetic brief."""
import unittest

from research_coverage import load_fixture, run_trial
from research_walkthrough import NEXT_STEP, walkthrough


class ResearchWalkthroughTests(unittest.TestCase):
    def test_expanded_search_emits_brief_but_retains_explicit_open_gap(self):
        results = run_trial(load_fixture())["decorrenza"]["expanded"][None]
        packet, status = walkthrough("expanded")
        self.assertEqual(status, "scheda-pronta")
        self.assertEqual(packet["esame-campione"]["fuori-dalla-lista"], 0)
        self.assertEqual(packet["contrari"][0]["riferimento"], "a-negativa")
        self.assertEqual(packet["lacune"], [NEXT_STEP])
        self.assertEqual(results["missed_adverse"], ["a-parafrasi"])

    def test_literal_search_has_no_adverse_source_in_sheet_but_makes_no_claim(self):
        literal, _ = walkthrough("baseline")
        expanded, _ = walkthrough("expanded")
        self.assertEqual(literal["quesito"], expanded["quesito"])
        self.assertEqual(literal["bozza"], expanded["bozza"])
        self.assertEqual(literal["lacune"], expanded["lacune"])
        self.assertEqual(literal["stato-contrari"], "nessun-contrario-fornito")
        self.assertEqual(expanded["stato-contrari"], "presenti-nel-campione")
        self.assertEqual(len(expanded["a-favore"]) - len(literal["a-favore"]), 1)

    def test_cutting_search_output_is_visible_even_without_any_adverse_source_in_sheet(self):
        cut, status = walkthrough("expanded", 4)
        self.assertEqual(status, "scheda-pronta")
        self.assertEqual(cut["esame-campione"]["fuori-dalla-lista"], 1)
        self.assertEqual(cut["contrari"], [])
        self.assertEqual(cut["lacune"], [NEXT_STEP])

    def test_tiny_budget_does_not_generate_partial_brief(self):
        self.assertEqual(walkthrough("expanded", budget=300),
                         (None, "scheda-integrale-fuori-budget"))
