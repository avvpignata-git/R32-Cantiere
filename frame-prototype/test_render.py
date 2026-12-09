import json
from pathlib import Path
import unittest

from render import render


class FrameViewTests(unittest.TestCase):
    def setUp(self):
        self.frame = json.loads(Path(__file__).with_name("frame.json").read_text())

    def test_links_and_backlinks(self):
        result = render(self.frame)
        for entry in self.frame["entries"]:
            self.assertIn(f'id="{entry["id"]}"', result)
            self.assertIn(f'href="#{entry["id"]}"', result)
        self.assertIn("synthetic-v1", result)
        self.assertEqual(result, render(self.frame))

    def test_missing_target(self):
        self.frame["entries"][0]["links"].append("missing")
        with self.assertRaisesRegex(ValueError, "Unknown target"):
            render(self.frame)

    def test_duplicate_id(self):
        self.frame["entries"].append(self.frame["entries"][0])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            render(self.frame)

    def test_html_escaping(self):
        self.frame["title"] = "<em>Test</em>"
        self.assertIn("&lt;em&gt;Test&lt;/em&gt;", render(self.frame))
