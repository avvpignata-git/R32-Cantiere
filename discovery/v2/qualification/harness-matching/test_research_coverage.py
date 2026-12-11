"""Initial differential retrieval test against a manually labelled synthetic corpus."""
import sqlite3
import unittest


class ResearchCoverageTests(unittest.TestCase):
    def test_literal_search_misses_one_contrary_source_using_different_terms(self):
        rows = (
            ("regola", "Il termine decorre dalla comunicazione."),
            ("verbale", "La data della notifica non risulta dal registro."),
            ("fuori-tema", "Il registro delle tariffe riporta un importo."),
        )
        expected = {"regola", "verbale"}  # Gold labels only for this fixture.
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE VIRTUAL TABLE trial USING fts5(id UNINDEXED, text)")
            db.executemany("INSERT INTO trial VALUES (?, ?)", rows)

            def find(query):
                return {r[0] for r in db.execute("SELECT id FROM trial WHERE trial MATCH ?", (query,))}

            self.assertEqual(expected - find('"comunicazione"'), {"verbale"})
            self.assertEqual(find('"comunicazione" OR "notifica"'), expected)
            self.assertEqual(len(expected), 2)


class DifferentialTests(unittest.TestCase):
    def setUp(self):
        from research_coverage import load_fixture, run_trial
        self.fixture = load_fixture()
        self.result = run_trial(self.fixture)

    def test_expansion_recovers_relevant_sources_but_also_more_noise(self):
        for topic in self.result.values():
            literal, expanded = (topic[s][None] for s in ("baseline", "expanded"))
            self.assertEqual(len(literal["missed"]) - len(expanded["missed"]), 2)
            self.assertEqual(len(expanded["noise"]) - len(literal["noise"]), 1)

    def test_negated_and_paraphrased_evidence_are_distinct(self):
        expanded = self.result["decorrenza"]["expanded"][None]
        self.assertIn("a-negativa", expanded["found"])
        self.assertEqual(expanded["missed_adverse"], ["a-parafrasi"])
        self.assertIn("non", self.fixture["documents"]["a-negativa"].split())
        self.assertIn("non", self.fixture["documents"]["a-parafrasi"].split())

    def test_top_two_can_hide_adverse_result_that_exists_in_full_list(self):
        expanded = self.result["decorrenza"]["expanded"]
        self.assertIn("a-negativa", expanded[2]["missed_adverse"])
        self.assertIn("a-negativa", expanded[4]["missed_adverse"])
        self.assertNotIn("a-negativa", expanded[None]["missed_adverse"])
        self.assertEqual(expanded[2]["truncated"], 3)

    def test_deterministic_order_and_top_k_prefix(self):
        from research_coverage import run_trial
        reverse = {**self.fixture, "documents": dict(reversed(list(self.fixture["documents"].items())))}
        self.assertEqual(self.result, run_trial(reverse))
        for topic in self.result.values():
            for strategy in topic.values():
                for cap in (2, 4):
                    self.assertEqual(strategy[cap]["found"], strategy[None]["found"][:cap])


if __name__ == "__main__":
    unittest.main()
