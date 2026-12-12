import dataclasses
from http.client import HTTPConnection
import unittest
from unittest.mock import patch

import test_local_route as wire
from ollama_local_lab import MODEL
from model_identity_lab import FIXTURE_REV,run_if_observed

ROW={"name":MODEL,"model":MODEL,"digest":FIXTURE_REV}
GOOD=(200,wire.encoded({"models":[ROW]}))
EMPTY=(200,wire.encoded({"models":[]}))
WRONG=(200,wire.encoded({"models":[{**ROW,"digest":"0"*64}]}))

class TestIdentity(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(HTTPConnection,"connect",wire.fixture_connect))

    def observe(self,tags,loaded,expected,paths,current=lambda:wire.SCOPE):
        with wire.Case() as w:
            w.inventories={"/api/tags":list(tags),"/api/ps":list(loaded)}
            self.assertEqual(run_if_observed(wire.PACKET,current,w.port),expected)
            self.assertEqual([x[0] for x in w.seen],paths)
        return w

    def test_exact_observed_version_before_and_after(self):
        self.observe([GOOD,GOOD],[GOOD,GOOD],wire.EXPECTED,
            ["/api/tags","/api/ps","/api/chat","/api/tags","/api/ps"])

    def test_installed_is_not_loaded(self):
        self.observe([GOOD],[EMPTY],None,["/api/tags","/api/ps"])

    def test_same_name_new_weights_do_not_start(self):
        self.observe([WRONG],[],None,["/api/tags"])
        self.observe([GOOD],[WRONG],None,["/api/tags","/api/ps"])

    def test_unknown_alias_duplicate_and_invalid_inventory_do_not_start(self):
        for rows in ([{**ROW,"name":"alias"}],[ROW,ROW],[{**ROW,"digest":"unknown"}],[False]):
            with self.subTest(rows=rows):
                self.observe([(200,wire.encoded({"models":rows}))],[],None,["/api/tags"])
        self.observe([(307,b"")],[],None,["/api/tags"])

    def test_loaded_digest_changes_after_chat_result_is_not_accepted(self):
        self.observe([GOOD,GOOD],[GOOD,WRONG],None,
            ["/api/tags","/api/ps","/api/chat","/api/tags","/api/ps"])

    def test_project_revision_still_checked_at_return(self):
        states=iter([wire.SCOPE,dataclasses.replace(wire.SCOPE,revision="v3")])
        self.observe([GOOD,GOOD],[GOOD,GOOD],None,
            ["/api/tags","/api/ps","/api/chat","/api/tags","/api/ps"],
            current=lambda:next(states))

if __name__=="__main__":
    unittest.main(verbosity=2)
