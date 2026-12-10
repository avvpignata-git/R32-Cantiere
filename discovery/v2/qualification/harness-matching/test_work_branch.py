import unittest
from dataclasses import replace

from work_branch import Draft, WorkState, lineage, select_draft


class WorkBranchTests(unittest.TestCase):
    def setUp(self):
        self.records = {
            ("p", "root"): Draft("p", None, "Ipotesi iniziale"),
            ("p", "a"): Draft("p", "root", "Sviluppo A"),
            ("p", "b"): Draft("p", "root", "Sviluppo alternativo B"),
            ("p", "a2"): Draft("p", "a", "Appendice A"),
        }
        self.state = WorkState("p", "root", "a", 9, "r7", ("decisione-1",))

    def test_sibling_candidate_stays_out_of_selected_history(self):
        for tip, expected in (("a2", ["root", "a", "a2"]), ("b", ["root", "b"])):
            self.assertEqual([key for key, _ in lineage("p", self.records, tip)], expected)

    def test_switch_changes_only_local_selection(self):
        before = self.records.copy()
        changed = select_draft(self.state, self.records, expected_version=9, target="b")
        self.assertEqual(changed, replace(self.state, active="b", selection_version=10))
        self.assertEqual(self.state.active, "a")
        self.assertEqual(self.records, before)

    def test_stale_selection_rejected_even_after_return_to_same_tip(self):
        b = select_draft(self.state, self.records, expected_version=9, target="b")
        a = select_draft(b, self.records, expected_version=10, target="a")
        self.assertEqual(a.active, "a")
        for version in (9, 10, True, 11.0):
            with self.subTest(version=version), self.assertRaisesRegex(ValueError, "stale"):
                select_draft(a, self.records, expected_version=version, target="b")

    def test_same_tip_is_idempotent(self):
        self.assertIs(select_draft(self.state, self.records, expected_version=9, target="a"), self.state)

    def test_orphan_or_foreign_parent_rejected(self):
        self.records[("q", "remote")] = Draft("q", None, "Non pertinente")
        for parent in ("remote", "missing"):
            self.records[("p", "candidate")] = Draft("p", parent, "Proposta")
            with self.subTest(parent=parent), self.assertRaisesRegex(ValueError, "unavailable"):
                select_draft(self.state, self.records, expected_version=9, target="candidate")
        self.records[("p", "remote")] = self.records[("q", "remote")]
        with self.assertRaisesRegex(ValueError, "unavailable"):
            select_draft(self.state, self.records, expected_version=9, target="remote")

    def test_cycle_rejected(self):
        self.records[("p", "root")] = Draft("p", "a2", "Radice alterata")
        with self.assertRaisesRegex(ValueError, "ancestry"):
            select_draft(self.state, self.records, expected_version=9, target="b")

    def test_same_project_but_different_tree_rejected(self):
        self.records[("p", "root2")] = Draft("p", None, "Altro incarico")
        with self.assertRaisesRegex(ValueError, "work tree"):
            select_draft(self.state, self.records, expected_version=9, target="root2")

    def test_invalid_or_overlong_lineage_rejected(self):
        with self.assertRaises(ValueError):
            lineage("p", self.records, None)
        parent = "root"
        for i in range(128):
            tip = str(i)
            self.records[("p", tip)] = Draft("p", parent, "Nuovo livello")
            parent = tip
        with self.assertRaisesRegex(ValueError, "ancestry"):
            lineage("p", self.records, parent)
