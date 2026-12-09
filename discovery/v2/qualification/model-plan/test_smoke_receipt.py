import unittest
from dataclasses import replace
from smoke_receipt import Receipt, eligible

fixture = Receipt("anthropic","claude-code-native-plan","local-profile-a",1000,True,True,True,True,True,"human-checked-current-settings")
class ReceiptTests(unittest.TestCase):
    def test_scoped_fresh_hypothetical_receipt(self):
        self.assertTrue(eligible(fixture,"anthropic","local-profile-a",1030))
        self.assertFalse(eligible(fixture,"google","local-profile-a",1030))
        self.assertFalse(eligible(fixture,"anthropic","local-profile-b",1030))
        self.assertFalse(eligible(fixture,"anthropic","local-profile-a",1601))
    def test_offline_probes_and_unknown_costs_do_not_clear_gate(self):
        for other in (replace(fixture,evidence_kind="offline-probe"), replace(fixture,extra_charges_disabled=False),
                      replace(fixture,explicit_api_credentials_absent=False), replace(fixture,native_route="api")):
            with self.subTest(other=other):
                self.assertFalse(eligible(other,"anthropic","local-profile-a",1030))

if __name__ == "__main__":
    unittest.main()
