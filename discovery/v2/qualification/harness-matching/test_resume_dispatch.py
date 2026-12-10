from dataclasses import replace
from hashlib import sha256
import json
import unittest
from unittest.mock import Mock

from context_budget import LAYERS, encoded
from resume_dispatch import ResumeRequest, ResumeSnapshot, resume_dispatch
from source_anchor import Anchor, Snapshot
from work_branch import Draft, WorkState, select_draft


class ResumeDispatchTests(unittest.TestCase):
    def setUp(self):
        p = self.p = "demo-a"
        self.state = WorkState(p, "root", "draft-a", 5, "proc-v2", ("decision-1",))
        self.local = ResumeSnapshot(self.state, 3, "task-v1", "Controlla il riferimento")
        self.request = ResumeRequest(p, 3, 5)
        self.records = {(p, k): Draft(p, parent, k)
                        for k, parent in (("root", None), ("draft-a", "root"), ("draft-b", "root"))}
        self.links = {(p, "root"): ("common", "not-approved", "foreign-copy"),
                      (p, "draft-a"): ("only-a",), (p, "draft-b"): ("only-b",)}
        self.allowed, self.snapshots, self.desc = {}, {}, {}
        for ident in ("common", "only-a", "only-b", "not-approved", "foreign-copy"):
            key = p, ident
            raw = b"Passaggio " + ident.encode()
            self.snapshots[key] = Snapshot("demo-b" if ident == "foreign-copy" else p,
                                           ident, "v1", "utf8-file", raw)
            self.allowed[key] = Anchor(*key, "v1", sha256(raw).hexdigest(), 0, len(raw))
            self.desc[key] = {"project": p, "approved": ident != "not-approved",
                              "priority": 10, "id": ident, "abstract": raw.decode()}
        self.rules = {k: {"scope": "studio" if i < 3 else p, "revision": "v1", "text": k}
                      for i, k in enumerate(LAYERS) if k not in ("evidence_refs", "current_task")}
        self.adapter = Mock(return_value="received")

    def dispatch(self, **args):
        defaults = dict(local=self.local, requested=self.request, records=self.records,
                        associations=self.links, allowed=self.allowed, snapshots=self.snapshots,
                        descriptions=self.desc, rules=self.rules, budget=4096, adapter=self.adapter)
        return resume_dispatch(**{**defaults, **args})

    def test_refused_requests_do_not_read_context_or_call_adapter(self):
        records = Mock()
        for req in (ResumeRequest("demo-b", 3, 5), ResumeRequest(self.p, 2, 5),
                    ResumeRequest(self.p, True, 5), ResumeRequest(self.p, 3, 4),
                    ResumeRequest(self.p, 3, True)):
            with self.subTest(req=req), self.assertRaises(ValueError):
                self.dispatch(requested=req, records=records)
        self.assertEqual(records.mock_calls, [])
        self.adapter.assert_not_called()

    def test_two_simulations_receive_identical_bounded_context(self):
        def alpha(wire):
            return json.loads(encoded({"message": json.loads(wire)}))["message"]

        def beta(wire):
            return json.loads(encoded(["context", json.loads(wire)]))[1]

        a = self.dispatch(adapter=alpha)
        b = self.dispatch(adapter=beta)
        self.assertEqual(a, b)
        layers = {row["layer"]: row for row in a.acknowledgement["layers"]}
        self.assertEqual(tuple(layers), LAYERS)
        self.assertEqual(json.loads(layers["current_task"]["text"]), {
            "approved_decisions": ["decision-1"],
            "procedure_revision": "proc-v2",
            "next_step": "Controlla il riferimento"})
        self.assertEqual([x["id"] for x in a.acknowledgement["optional_abstracts"]],
                         ["common", "only-a"])
        for excluded in (b"foreign-copy", b"not-approved", b"only-b", b"view_sha256"):
            self.assertNotIn(excluded, encoded(a.acknowledgement))
        self.assertEqual(a.audit["unavailable_link_count"], 2)

    def test_zero_calls_when_mandatory_context_does_not_fit(self):
        with self.assertRaisesRegex(ValueError, "mandatory context"):
            self.dispatch(budget=1)
        self.adapter.assert_not_called()
        self.dispatch()
        wire = self.adapter.call_args.args[0]
        smallest = {**json.loads(wire), "optional_abstracts": []}
        needed = len(encoded(smallest))
        with self.assertRaisesRegex(ValueError, "mandatory context"):
            self.dispatch(budget=needed - 1)
        self.assertEqual(self.adapter.call_count, 1)
        out = self.dispatch(budget=needed)
        self.assertEqual(self.adapter.call_args.args[0], encoded(smallest))
        self.assertEqual(out.audit["omitted_for_budget"], ["common", "only-a"])

    def test_branch_switch_and_return_invalidates_old_selection(self):
        self.dispatch()
        b = select_draft(self.state, self.records, expected_version=5, target="draft-b")
        rb = replace(self.request, selection_version=6)
        self.dispatch(local=replace(self.local, state=b), requested=rb)
        packet = json.loads(self.adapter.call_args.args[0])
        self.assertEqual([x["id"] for x in packet["optional_abstracts"]], ["common", "only-b"])
        returning = select_draft(b, self.records, expected_version=6, target="draft-a")
        with self.assertRaisesRegex(ValueError, "snapshot changed"):
            self.dispatch(local=replace(self.local, state=returning))
        self.assertEqual(self.adapter.call_count, 2)

    def test_inconsistent_rules_or_local_lineage_dont_call_adapter(self):
        for extra in ("current_task", "evidence_refs"):
            with self.assertRaisesRegex(ValueError, "five"):
                self.dispatch(rules={**self.rules, extra: {}})
        rules = {**self.rules, "issue": {**self.rules["issue"], "scope": "demo-b"}}
        with self.assertRaisesRegex(ValueError, "scope"):
            self.dispatch(rules=rules)
        with self.assertRaisesRegex(ValueError, "tree"):
            self.dispatch(local=replace(self.local, state=replace(self.state, root="elsewhere")))
        self.adapter.assert_not_called()

    def test_stale_source_never_reaches_adapter_even_when_task_can_proceed(self):
        key = self.p, "only-a"
        self.snapshots[key] = replace(self.snapshots[key], revision="v2")
        out = self.dispatch()
        self.assertNotIn(b"only-a", self.adapter.call_args.args[0])
        self.assertEqual(out.audit["unavailable_link_count"], 3)
        self.assertEqual(out.acknowledgement, "received")
        self.assertEqual(self.local.state, self.state)

    def test_invalid_or_ambiguous_decisions_are_not_silently_removed(self):
        for decisions in ((), ("decision-1", "decision-1"), ("esito\nfalso",)):
            with self.assertRaises(ValueError):
                self.dispatch(local=replace(
                    self.local, state=replace(self.state, approved_decisions=decisions)))
        self.adapter.assert_not_called()


if __name__ == "__main__":
    unittest.main()
