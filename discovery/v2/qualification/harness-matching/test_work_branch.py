import unittest

from work_branch import Draft, lineage


class WorkBranchTests(unittest.TestCase):
    def test_sibling_candidate_stays_out_of_selected_history(self):
        records = {
            ("p", "root"): Draft("p", None, "Ipotesi iniziale"),
            ("p", "a"): Draft("p", "root", "Sviluppo A"),
            ("p", "b"): Draft("p", "root", "Sviluppo alternativo B"),
        }
        before = records.copy()
        self.assertEqual([key for key, _ in lineage("p", records, "a")], ["root", "a"])
        self.assertEqual([key for key, _ in lineage("p", records, "b")], ["root", "b"])
        self.assertEqual(records, before)
