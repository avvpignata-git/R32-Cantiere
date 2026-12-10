import hashlib
import unittest

from branch_sources import read_for_active_draft
from source_anchor import Anchor, Snapshot
from work_branch import Draft, WorkState, select_draft


class BranchSourcesTests(unittest.TestCase):
    def test_sibling_reference_is_hidden_until_explicit_switch(self):
        project = "p"
        state = WorkState(project, "r", "a", 0, "proc-v1", ("decision-1",))
        records = {(project, k): Draft(project, parent, k)
                   for k, parent in (("r", None), ("a", "r"), ("b", "r"))}
        key = (project, "file")
        data = b"intro\nEvidence B\n"
        snapshots = {key: Snapshot(*key, "v1", "utf8-file", data)}
        allowed = {(project, "ref-b"): Anchor(
            *key, "v1", hashlib.sha256(data).hexdigest(), 6, 16)}
        linked = {(project, "b"): ("ref-b",)}
        with self.assertRaisesRegex(ValueError, "not linked"):
            read_for_active_draft(state, records, linked, allowed, snapshots, "ref-b")
        selected = select_draft(state, records, expected_version=0, target="b")
        self.assertEqual(read_for_active_draft(selected, records, linked,
                                               allowed, snapshots, "ref-b"), "Evidence B")
