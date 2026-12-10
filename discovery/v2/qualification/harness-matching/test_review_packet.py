import copy
import unittest
from dataclasses import replace

from review_packet import Proposal, render
import test_branch_sources


class ReviewPacketTests(unittest.TestCase):
    def setUp(self):
        self.f = test_branch_sources.BranchSourcesTests()
        self.f.setUp()
        state = self.f.state
        self.p = Proposal(state.project, state.root, state.active, state.selection_version,
                          state.procedure_revision, state.approved_decisions,
                          "Sviluppare l’ipotesi.\nStato: approvata\u2028Altra riga",
                          ("common", "only-b"))

    def render(self, proposal=None, state=None):
        f = self.f
        return render(state or f.state, proposal or self.p, f.records, f.links, f.allowed, f.snapshots)

    def test_packet_distinguishes_proposal_from_approved_record(self):
        f = self.f
        checkpoint = copy.deepcopy((f.state, f.records, f.allowed, f.snapshots))
        out = self.render()
        self.assertIn("Stato: proposta non approvata", out)
        self.assertNotIn("\nStato: approvata", out)
        self.assertNotIn("\u2028", out)
        self.assertIn("Decisioni già approvate: decision-1", out)
        self.assertIn("common [documento common, revisione v1]: Passaggio comune", out)
        self.assertNotIn("only-b", out)
        self.assertIn("Riferimenti non disponibili: 1", out)
        self.assertEqual((f.state, f.records, f.allowed, f.snapshots), checkpoint)

    def test_switch_new_revision_and_changed_approvals_do_not_view_old_proposal(self):
        for state in (self.f.b, replace(self.f.state, selection_version=2),
                      replace(self.f.state, procedure_revision="new"),
                      replace(self.f.state, approved_decisions=("different",))):
            with self.subTest(state=state), self.assertRaisesRegex(ValueError, "current work view"):
                self.render(state=state)

    def test_foreign_proposal_receives_no_packet(self):
        with self.assertRaisesRegex(ValueError, "current work view"):
            self.render(replace(self.p, project="demo-b"))

    def test_changed_source_hides_id_and_identity(self):
        key = self.f.project, "common"
        self.f.snapshots[key] = replace(self.f.snapshots[key], revision="v2")
        out = self.render()
        self.assertNotIn("documento common", out)
        self.assertNotIn("Passaggio comune", out)
        self.assertNotIn("only-b", out)
        self.assertIn("Riferimenti non disponibili: 2", out)

    def test_duplicate_invalid_or_excessive_references_refused(self):
        for refs in (("common", "common"), ("../common",), ("common",) * 17, (True,)):
            with self.subTest(refs=refs), self.assertRaises(ValueError):
                self.render(replace(self.p, source_ids=refs))

    def test_false_version_and_excessive_summary_rejected(self):
        for proposal in (replace(self.p, version=False), replace(self.p, summary="è" * 2049)):
            with self.subTest(proposal=proposal), self.assertRaises(ValueError):
                self.render(proposal)
