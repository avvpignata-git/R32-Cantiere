"""Synthetic fixture and result comparator. No provider SDK, network, or dispatch."""
import dataclasses
import hashlib
import json
from pathlib import Path
import sys
import unittest

from prepare_context_answer import plan

FIXTURE = Path(sys.argv.pop(1)).read_bytes().split(b"\n", 1)[0]
EXPECTED = "demo-a|v2|Il termine è di quindici giorni"
MOCK_ROUTE = "mock-cloud"
MOCK_RUN = "fixture-only"

@dataclasses.dataclass(frozen=True)
class Scope:
    project: str
    revision: str
    packet: str

def stamp(packet):
    doc = json.loads(packet)
    return Scope(doc["project"], doc["layers"][-1]["revision"],
                 hashlib.sha256(packet).hexdigest())

@dataclasses.dataclass(frozen=True)
class MockReturn:
    route: str
    run: str
    complete: bool
    actions: tuple[str, ...]
    text: str

def accepts(packet, active, receipt):
    # This never claims a provider authenticated the mock receipt.
    if active != stamp(packet) or (receipt.route, receipt.run) != (MOCK_ROUTE, MOCK_RUN):
        return False
    if receipt.complete is not True or receipt.actions:
        return False
    _, expected = plan(packet)
    return receipt.text.removesuffix("\n") == expected

class TestCloudFixture(unittest.TestCase):
    def setUp(self):
        self.scope = stamp(FIXTURE)
        self.good = MockReturn(MOCK_ROUTE, MOCK_RUN, True, (), EXPECTED)

    def test_exact_answer_not_available_as_copy(self):
        prompt, wanted = plan(FIXTURE)
        self.assertEqual(wanted, EXPECTED)
        self.assertNotIn(wanted.encode(), prompt)
        self.assertTrue(accepts(FIXTURE, self.scope, self.good))

    def test_changed_question_has_different_result_same_revision(self):
        modified = json.loads(FIXTURE)
        modified["layers"][4]["text"] = "La nota è fittizia"
        packet = json.dumps(modified).encode()
        self.assertNotEqual(plan(packet)[1], EXPECTED)
        self.assertFalse(accepts(FIXTURE, stamp(packet), self.good))

    def test_cross_project_is_rejected(self):
        modified = json.loads(FIXTURE)
        modified["layers"][4]["scope"] = "demo-b"
        with self.assertRaisesRegex(ValueError, "mixed scope"):
            plan(json.dumps(modified).encode())

    def test_stale_revision(self):
        self.assertFalse(accepts(FIXTURE, dataclasses.replace(self.scope, revision="v3"), self.good))

    def test_false_provenance(self):
        for values in ({"route":"mock-desktop"}, {"run":"other-fixture"}, {"complete": False}):
            with self.subTest(values=values):
                self.assertFalse(accepts(FIXTURE, self.scope, dataclasses.replace(self.good, **values)))

    def test_no_actions_or_partial_return(self):
        for values in ({"actions":("mock-only",)}, {"text": "demo-a|v2"}, {"text": EXPECTED + "\nextra"}):
            with self.subTest(values=values):
                self.assertFalse(accepts(FIXTURE, self.scope, dataclasses.replace(self.good, **values)))
        self.assertTrue(accepts(FIXTURE, self.scope, dataclasses.replace(self.good, text=EXPECTED+"\n")))

if __name__ == "__main__":
    unittest.main(verbosity=2)
