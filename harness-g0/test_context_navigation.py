"""Offline fixture for selective context loading, with synthetic documents only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


def read_context(read, topic):
    catalog = read("catalog")
    document_id = catalog[topic]
    return read(document_id)


class ContextNavigationTest(unittest.TestCase):
    def setUp(self):
        self.documents = {
            "catalog": {"target": "source-a", "other": "source-b"},
            "source-a": "Synthetic source A",
            "source-b": "Synthetic source B",
        }
        self.reads = []

    def read(self, document_id):
        self.reads.append(document_id)
        return self.documents[document_id]

    def test_reads_only_the_requested_branch(self):
        self.assertEqual(read_context(self.read, "target"), "Synthetic source A")
        self.assertEqual(self.reads, ["catalog", "source-a"])

    def test_missing_catalog_stops_before_reading_sources(self):
        del self.documents["catalog"]
        with self.assertRaisesRegex(KeyError, "catalog"):
            read_context(self.read, "target")
        self.assertEqual(self.reads, ["catalog"])

    def test_missing_source_stops_without_reading_unrelated_source(self):
        del self.documents["source-a"]
        with self.assertRaisesRegex(KeyError, "source-a"):
            read_context(self.read, "target")
        self.assertEqual(self.reads, ["catalog", "source-a"])

    def test_reads_real_files_selectively(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "catalog").write_text(json.dumps(self.documents["catalog"]), "utf-8")
            (root / "source-a").write_text(self.documents["source-a"], "utf-8")
            (root / "source-b").write_bytes(b"\xff")

            def read_file(document_id):
                self.reads.append(document_id)
                content = (root / document_id).read_text("utf-8")
                return json.loads(content) if document_id == "catalog" else content

            self.assertEqual(read_context(read_file, "target"), "Synthetic source A")
            self.assertEqual(self.reads, ["catalog", "source-a"])
            (root / "source-a").unlink()
            self.reads.clear()
            with self.assertRaises(FileNotFoundError):
                read_context(read_file, "target")
            self.assertEqual(self.reads, ["catalog", "source-a"])


if __name__ == "__main__":
    unittest.main()
