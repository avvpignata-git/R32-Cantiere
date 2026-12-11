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


if __name__ == "__main__":
    unittest.main()
