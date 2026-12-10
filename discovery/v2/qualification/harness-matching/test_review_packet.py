import copy
import unittest

from review_packet import Proposal, render
import test_branch_sources


class ReviewPacketTests(unittest.TestCase):
    def test_packet_distinguishes_proposal_from_approved_record(self):
        f = test_branch_sources.BranchSourcesTests()
        f.setUp()
        state = f.state
        proposal = Proposal(state.project, state.root, state.active, state.selection_version,
                            "Sviluppare l’ipotesi.\nStato: approvata", ("common", "only-b"))
        checkpoint = copy.deepcopy((state, f.records, f.allowed, f.snapshots))
        out = render(state, proposal, f.records, f.links, f.allowed, f.snapshots)
        self.assertIn("Stato: proposta non approvata", out)
        self.assertNotIn("\nStato: approvata", out)
        self.assertIn("Decisioni già approvate: decision-1", out)
        self.assertIn("Passaggio comune", out)
        self.assertNotIn("only-b", out)
        self.assertIn("Riferimenti non disponibili: 1", out)
        self.assertEqual((state, f.records, f.allowed, f.snapshots), checkpoint)
