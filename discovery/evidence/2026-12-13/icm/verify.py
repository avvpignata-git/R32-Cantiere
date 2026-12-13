from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

tools = Path(sys.argv.pop(1)).resolve()

class Qualification(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sources = self.root / "fonti"
        self.sources.mkdir()
        self.doc = self.sources / "Registro prova.md"
        self.doc.write_text("# Ricezione\nVersione uno\n", encoding="utf-8")
        self.entry = self.root / "AGENTS.md"
        self.entry.write_text("# Ingresso\n[Registro](fonti/Registro%20prova.md#ricezione)\n", encoding="utf-8")
    def call(self, tool, *args):
        return subprocess.run([sys.executable, "-IB", str(tools / (tool + ".py")), *map(str,args)],
                              cwd=self.root, env={"PATH":"/usr/bin:/bin", "HOME":str(self.root)},
                              capture_output=True, text=True, timeout=5)
    def test_graph_lists_file_not_fragment(self):
        p = self.root / "links.jsonl"
        self.assertEqual(self.call("links", self.root, "--graph", p).returncode, 0)
        edges = [o["edge"] for o in map(json.loads,p.read_text().splitlines()) if "edge" in o]
        self.assertIn(["AGENTS.md","fonti/Registro prova.md"],edges)
    def test_missing_document_fails(self):
        self.doc.unlink()
        self.assertEqual(self.call("links", self.root).returncode, 1)
    def test_replaced_heading_does_not_fail(self):
        self.doc.write_text("# Altro titolo\nVersione uno\n",encoding="utf-8")
        self.assertEqual(self.call("links", self.root).returncode, 0)
    def test_replaced_content_at_same_path_does_not_fail(self):
        checksum = hashlib.sha256(self.doc.read_bytes()).digest()
        self.doc.write_text("# Ricezione\nVersione due\n",encoding="utf-8")
        self.assertNotEqual(hashlib.sha256(self.doc.read_bytes()).digest(), checksum)
        self.assertEqual(self.call("links",self.root).returncode,0)
    def test_index_keeps_human_title_and_relative_encoded_path(self):
        self.assertEqual(self.call("index", "fonti").returncode, 0)
        ix = (self.sources / "_index.md").read_text()
        self.assertIn("[Ricezione](Registro%20prova.md)",ix)
    def test_index_is_repeatable_and_keeps_source_unchanged(self):
        original=self.doc.read_bytes()
        p=self.sources / "_index.md"
        self.assertEqual(self.call("index", "fonti").returncode, 0)
        saved=p.read_bytes()
        self.assertEqual(self.call("index", "fonti").returncode, 0)
        self.assertEqual(p.read_bytes(),saved)
        self.assertEqual(self.doc.read_bytes(),original)
    def test_planned_input_and_reference_not_equivalent(self):
        self.entry.write_text("# Ingresso\n## Inputs\n- pending `fonti/registro-futuro.md`\n",encoding="utf-8")
        self.assertEqual(self.call("links", self.root).returncode,0)
        self.entry.write_text("# Ingresso\n## Inputs\n- reference `fonti/registro-futuro.md`\n",encoding="utf-8")
        self.assertEqual(self.call("links", self.root).returncode,1)
    def test_localized_inputs_heading_not_a_contract(self):
        self.entry.write_text("# Ingresso\n## Materia in ingresso\n- reference `fonti/registro-futuro.md`\n",encoding="utf-8")
        result=self.call("links",self.root)
        self.assertEqual(result.returncode,0)
        self.assertIn("0 links and inputs checked",result.stdout)
unittest.main()
