"""Start the route from a found source to a checkable text fragment."""
import unittest

from context_walk import Reads, fixture, progressive


class SourceToParagraphTests(unittest.TestCase):
    def test_workspace_index_finds_literal_counter_evidence_for_draft_note(self):
        with fixture() as (root, _):
            _, docs = progressive(Reads(root), "decorrenza")
            paragraph = "Resta da verificare la ricezione: il destinatario dichiara di non aver ricevuto la lettera."
            quote = "non aver ricevuto la lettera"
            self.assertIn(quote, paragraph)
            candidates = [rid for rid, raw in docs.items() if quote.encode() in raw]
            self.assertEqual(candidates, ["a-parafrasi"])
