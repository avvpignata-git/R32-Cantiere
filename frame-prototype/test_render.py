from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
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

class FragmentParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids[attributes["id"]] += 1
        href = attributes.get("href", "")
        if tag == "a" and href.startswith("#"):
            self.targets.add(href[1:])


class FrameFragmentTests(unittest.TestCase):
    def test_fragment_links_resolve_after_entry_reordering(self):
        fixture = Path(__file__).with_name("frame.json").read_text()
        frame = json.loads(fixture)
        original = FragmentParser()
        original.feed(render(frame))
        frame["entries"].reverse()
        reordered = FragmentParser()
        reordered.feed(render(frame))

        self.assertTrue(original.targets)
        self.assertEqual(original.targets, reordered.targets)
        self.assertEqual(original.ids, reordered.ids)
        for target in reordered.targets:
            self.assertEqual(reordered.ids[target], 1, target)

    def test_command_writes_navigable_html(self):
        directory = Path(__file__).resolve().parent
        with TemporaryDirectory() as temporary:
            output = Path(temporary) / "frame.html"
            subprocess.run(
                [sys.executable, str(directory / "render.py"),
                 str(directory / "frame.json"), str(output)],
                cwd=temporary,
                check=True,
                timeout=10,
            )
            document = FragmentParser()
            document.feed(output.read_text(encoding="utf-8"))

        for target in ("event-receipt", "issue-delivery", "source-register"):
            self.assertIn(target, document.targets)
            self.assertEqual(document.ids[target], 1)

    def test_section_anchors_do_not_collide_with_entry_ids(self):
        frame = json.loads(Path(__file__).with_name("frame.json").read_text())
        frame["entries"].append({
            "id": "section-event",
            "kind": "event",
            "label": "Voce sintetica",
            "text": "",
            "links": ["event-receipt"],
        })
        document = FragmentParser()
        document.feed(render(frame))

        self.assertIn("section-event", document.targets)
        for target in document.targets:
            self.assertEqual(document.ids[target], 1, target)

    def test_command_reports_file_errors(self):
        directory = Path(__file__).resolve().parent
        with TemporaryDirectory() as temporary:
            scratch = Path(temporary)
            broken = scratch / "broken.json"
            broken.write_text("{", encoding="utf-8")
            output = scratch / "frame.html"
            output.write_text("previous output", encoding="utf-8")
            absent_output = scratch / "absent" / "frame.html"
            for source, destination, failing_path in (
                (broken, output, broken),
                (scratch / "missing.json", output, scratch / "missing.json"),
                (directory / "frame.json", absent_output, absent_output),
            ):
                with self.subTest(path=failing_path):
                    result = subprocess.run(
                        [sys.executable, str(directory / "render.py"),
                         str(source), str(destination)],
                        cwd=scratch,
                        capture_output=True,
                        text=True,
                        timeout=10,
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(f"{failing_path}:", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(output.read_text(encoding="utf-8"), "previous output")
