import json
import unittest

from context_walk import Reads, WalkStopped, eager, fixture, progressive
from research_coverage import load_fixture


class ContextWalkTests(unittest.TestCase):
    def test_selective_walk_matches_independent_gold_for_both_questions(self):
        gold = load_fixture()["topics"]
        with fixture() as (root, inventory):
            for task in gold:
                with self.subTest(task=task):
                    progressive_reader, eager_reader = Reads(root), Reads(root)
                    result = progressive(progressive_reader, task)
                    self.assertEqual(result, eager(eager_reader, task, inventory))
                    self.assertEqual(set(result[1]), set(gold[task]["gold"]))
                    self.assertLess(progressive_reader.byte_count, eager_reader.byte_count)

    def test_reads_only_entry_relevant_collection_rules_and_source_files(self):
        with fixture() as (root, _):
            reader = Reads(root)
            progressive(reader, "decorrenza")
            self.assertEqual([k for k, _ in reader.trace][:3],
                             ["catalogo/ingresso", "catalogo/pratica-a", "regole/studio"])
            self.assertNotIn("catalogo/pratica-b", dict(reader.trace))
            self.assertTrue(all(k.startswith("fonti/a-") for k, _ in reader.trace[3:]))

    def test_missing_source_and_missing_entry_never_yield_partial_context(self):
        with fixture() as (root, _):
            (root / "fonti/a-negativa").unlink()
            with self.assertRaisesRegex(WalkStopped, "^materiale-richiesto-non-disponibile$"):
                progressive(Reads(root), "decorrenza")
            (root / "catalogo/ingresso").unlink()
            with self.assertRaisesRegex(WalkStopped, "^materiale-richiesto-non-disponibile$"):
                progressive(Reads(root), "decorrenza")

    def test_limit_has_explicit_stop_even_when_eager_would_read_more(self):
        with fixture() as (root, inventory):
            first = Reads(root)
            progressive(first, "decorrenza")
            self.assertEqual(progressive(Reads(root, first.byte_count), "decorrenza"),
                             progressive(Reads(root), "decorrenza"))
            with self.assertRaisesRegex(WalkStopped, "limite-lettura"):
                eager(Reads(root, first.byte_count), "decorrenza", inventory)
            with self.assertRaisesRegex(WalkStopped, "limite-lettura"):
                progressive(Reads(root, first.byte_count - 1), "decorrenza")

    def test_omitting_a_valid_source_from_index_is_not_detected_as_missing(self):
        with fixture() as (root, _):
            index = root / "catalogo/pratica-a"
            row = json.loads(index.read_text(encoding="utf-8"))
            row["fonti"].remove("a-parafrasi")
            index.write_text(json.dumps(row), encoding="utf-8")
            _, found = progressive(Reads(root), "decorrenza")
            self.assertNotIn("a-parafrasi", found)
            self.assertIn("a-parafrasi", load_fixture()["topics"]["decorrenza"]["gold"])
