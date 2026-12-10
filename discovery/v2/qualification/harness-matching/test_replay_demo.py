import unittest

from replay_demo import simulated_roundtrip
import test_branch_sources


class ReplayDemoTests(unittest.TestCase):
    def test_two_mock_formats_resume_identical_local_context(self):
        fixture = test_branch_sources.BranchSourcesTests()
        fixture.setUp()
        packet, _ = fixture.packet(fixture.b)
        alpha = simulated_roundtrip(packet, fixture.b, "alpha")
        beta = simulated_roundtrip(packet, fixture.b, "beta")
        self.assertEqual(alpha, beta)
        self.assertEqual(alpha["procedure_revision"], "proc-v1")
        self.assertEqual(alpha["decisions"], ["decision-1"])
