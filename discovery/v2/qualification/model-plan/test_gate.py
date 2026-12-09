import unittest
from dataclasses import replace
from gate import Evidence,Decision,admit,codex_account_probe

good=Evidence("manual_verified",True,True,"included_plan",True,"available",True)

class Gate(unittest.TestCase):
    def test_native_signed_out(self):
        self.assertEqual(codex_account_probe({"id":1,"result":{"requiresOpenaiAuth":True,"account":None}}),Decision.AUTH_REQUIRED)
    def test_identity_is_not_billing(self):
        self.assertEqual(codex_account_probe({"id":1,"result":{"requiresOpenaiAuth":True,"account":{"type":"chatgpt"}}}),Decision.NOT_VERIFIED)
    def test_bad_reply(self):
        for m in ({"id":True}, {"id":2,"result":{}}, {"id":1,"error":{}}, {"id":1,"result":{"requiresOpenaiAuth":False}}):
            self.assertEqual(codex_account_probe(m),Decision.NOT_VERIFIED)
    def test_no_guessing_from_mock(self):
        self.assertEqual(admit(replace(good,source="mock")),Decision.NOT_VERIFIED)
    def test_no_automatic_provider_fallback(self):
        self.assertEqual(admit(replace(good,user_selected_provider=False)),Decision.NOT_VERIFIED)
    def test_consent_needed(self):
        self.assertEqual(admit(replace(good,plan_consent=False)),Decision.CONSENT_REQUIRED)
    def test_quota_exceeded(self):
        self.assertEqual(admit(replace(good,quota_state="exhausted")),Decision.QUOTA_LIMITED)
    def test_no_paid_routes(self):
        for changes in ({"paid_overage_disabled":False},{"billing_path":"api_key"},{"billing_path":"unknown"}):
            self.assertEqual(admit(replace(good,**changes)),Decision.PAID_OR_UNKNOWN)
    def test_manual_candidate_only(self):
        self.assertEqual(admit(good),Decision.ELIGIBLE_FOR_MANUAL_SMOKE)
