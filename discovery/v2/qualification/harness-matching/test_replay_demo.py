import copy
import unittest
from dataclasses import replace

from replay_demo import assess_receipt, simulated_roundtrip
import test_branch_sources
from work_branch import select_draft


class ReplayDemoTests(unittest.TestCase):
    def setUp(self):
        self.fixture = test_branch_sources.BranchSourcesTests()
        self.fixture.setUp()
        self.a, self.b = self.fixture.state, self.fixture.b
        self.packet_a = self.fixture.packet(self.a)[0]
        self.packet_b = self.fixture.packet(self.b)[0]
        self.receipt = simulated_roundtrip(self.packet_a, self.a, "alpha")

    def test_two_mock_formats_acknowledge_the_same_view_without_mutation(self):
        before = copy.deepcopy(self.packet_a)
        for transport in ("alpha", "beta"):
            with self.subTest(transport=transport):
                r = simulated_roundtrip(self.packet_a, self.a, transport)
                self.assertEqual(r, self.receipt)
                self.assertEqual(assess_receipt(self.packet_a, self.a, r), "acknowledged")
        self.assertEqual(self.packet_a, before)
        self.assertEqual(self.a.approved_decisions, ("decision-1",))
        self.assertEqual(self.a.procedure_revision, "proc-v1")

    def test_prior_branch_refused_even_when_decisions_match(self):
        self.assertEqual(self.a.approved_decisions, self.b.approved_decisions)
        self.assertEqual(assess_receipt(self.packet_b, self.b, self.receipt),
                         "stale_or_different_view")
        self.assertEqual(assess_receipt(self.packet_a, self.b, self.receipt),
                         "stale_or_different_view")

    def test_return_to_original_branch_does_not_restore_receipt(self):
        back = select_draft(self.b, self.fixture.records, expected_version=1, target="a")
        self.assertEqual((back.active, back.selection_version), ("a", 2))
        self.assertEqual(assess_receipt(self.packet_a, back, self.receipt),
                         "stale_or_different_view")

    def test_new_procedure_revision_or_layer_text_invalidates_receipt(self):
        new = replace(self.a, procedure_revision="proc-v2")
        changed = copy.deepcopy(self.packet_a)
        changed["layers"][-1]["text"] = "Mandato rivisto"
        for packet, state in ((self.packet_a, new), (changed, self.a)):
            with self.subTest(state=state):
                self.assertEqual(assess_receipt(packet, state, self.receipt),
                                 "stale_or_different_view")

    def test_source_leaving_packet_invalidates_old_receipt(self):
        key = self.fixture.project, "common"
        self.fixture.snapshots[key] = replace(self.fixture.snapshots[key], revision="v2")
        changed, _ = self.fixture.packet(self.a)
        self.assertEqual(changed["optional_abstracts"], [])
        self.assertEqual(assess_receipt(changed, self.a, self.receipt), "stale_or_different_view")

    def test_output_may_not_edit_state_and_must_ack_exact_decisions(self):
        for extra in ({"new_active": "b"}, {"procedure_revision": "new"}, {"approve": True}):
            self.assertEqual(assess_receipt(self.packet_a, self.a, {**self.receipt, **extra}),
                             "invalid_receipt")
        for claim in ([], ["different"], ["decision-1", "decision-1"]):
            self.assertEqual(assess_receipt(self.packet_a, self.a, {
                **self.receipt, "acknowledged_decision_ids": claim}), "different_decisions")

    def test_missing_context_or_foreign_project_refuses(self):
        for packet in (None, {**self.packet_a, "project": "demo-b"},
                       {**self.packet_a, "layers": self.packet_a["layers"][:-1]}):
            self.assertEqual(assess_receipt(packet, self.a, self.receipt),
                             "local_view_unavailable")
