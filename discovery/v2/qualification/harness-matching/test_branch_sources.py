import hashlib
import unittest
from dataclasses import replace

from branch_sources import context_for_draft, read_for_active_draft
from context_budget import LAYERS, encoded
from source_anchor import Anchor, Snapshot
from work_branch import Draft, WorkState, select_draft


class BranchSourcesTests(unittest.TestCase):
    def setUp(self):
        p = self.project = "demo-a"
        self.state = WorkState(p, "r", "a", 0, "proc-v1", ("decision-1",))
        self.records = {(p, k): Draft(p, parent, k)
                        for k, parent in (("r", None), ("a", "r"), ("b", "r"))}
        self.links = {(p, "r"): ("common",), (p, "b"): ("only-b", "common")}
        self.allowed, self.snapshots, self.desc = {}, {}, {}
        for ident, text in (("common", "Passaggio comune"), ("only-b", "Passaggio B isolato")):
            key = p, ident
            raw = b"intro\n" + text.encode() + b"\nfine"
            self.snapshots[key] = Snapshot(*key, "v1", "utf8-file", raw)
            self.allowed[key] = Anchor(*key, "v1", hashlib.sha256(raw).hexdigest(),
                                       6, 6 + len(text.encode()))
            self.desc[key] = {"project": p, "approved": True, "priority": 10,
                              "id": ident, "abstract": f"Riassunto locale: {text}"}
        self.required = {k: {"scope": "studio" if i < 3 else p, "revision": "v1", "text": k}
                         for i, k in enumerate(LAYERS) if k != "evidence_refs"}
        self.b = select_draft(self.state, self.records, expected_version=0, target="b")

    def read(self, state, key):
        return read_for_active_draft(state, self.records, self.links, self.allowed,
                                     self.snapshots, key)

    def packet(self, state, budget=4096):
        return context_for_draft(state, self.records, self.links, self.allowed,
                                 self.snapshots, self.desc, self.required, budget)

    def test_sibling_kept_out_and_exact_after_switch(self):
        with self.assertRaisesRegex(ValueError, "not linked"):
            self.read(self.state, "only-b")
        self.assertEqual(self.read(self.b, "only-b"), "Passaggio B isolato")
        for marker in (b"only-b", b"Passaggio B"):
            self.assertNotIn(marker, encoded(self.packet(self.state)))

    def test_common_source_inherited_once_order_stable(self):
        first = self.packet(self.b)
        self.links[(self.project, "b")] = ("common", "only-b", "common")
        self.assertEqual(first, self.packet(self.b))
        self.assertEqual([x["id"] for x in first[0]["optional_abstracts"]], ["common", "only-b"])
        self.assertEqual(self.read(self.b, "common"), self.read(self.state, "common"))

    def test_stale_source_neither_resolved_nor_projected(self):
        key = self.project, "only-b"
        self.snapshots[key] = replace(self.snapshots[key], revision="v2")
        packet = self.packet(self.b)
        self.assertNotIn(b"only-b", encoded(packet))
        self.assertEqual(packet[1]["unavailable_link_count"], 1)
        with self.assertRaises(ValueError):
            self.read(self.b, "only-b")

    def test_other_project_source_and_unapproved_abstract_do_not_leak(self):
        key = self.project, "only-b"
        self.snapshots[key] = replace(self.snapshots[key], project="demo-b")
        self.desc[(self.project, "common")]["approved"] = False
        result = self.packet(self.b)
        self.assertEqual(result[0]["optional_abstracts"], [])
        self.assertNotIn(b"only-b", encoded(result))
        self.assertNotIn(b"Passaggio comune", encoded(result))
        with self.assertRaises(ValueError):
            self.read(self.b, "only-b")

    def test_budget_counts_only_eligible_sources(self):
        bound = len(encoded(self.packet(self.state)[0]))
        packet, audit = self.packet(self.state, bound)
        self.assertEqual([row["layer"] for row in packet["layers"]], list(LAYERS))
        self.assertNotIn(b"only-b", encoded(audit))
        self.assertIsNone(self.packet(self.state, 1)[0])

    def test_no_overriding_local_derived_sources_or_active_state(self):
        with self.assertRaises(ValueError):
            self.read(self.state, {"id": "only-b", "active": "b"})
        self.required["evidence_refs"] = {"scope": self.project, "revision": "v1", "text": "untrusted"}
        with self.assertRaisesRegex(ValueError, "source layer is derived"):
            self.packet(self.state)
        self.assertEqual((self.state.active, self.state.approved_decisions), ("a", ("decision-1",)))
