import unittest

from research_brief import Finding, research_brief
from specialist_review_example import example


class ResearchBriefTests(unittest.TestCase):
    def test_support_counter_evidence_and_unresolved_question_stay_separate(self):
        f = example()
        args = [f[k] for k in ("state", "records", "associations", "allowed", "snapshots")]
        result = research_brief(*args, (Finding("regola", "a-favore"),
                                       Finding("verbale", "contrari")), ("Manca la data.",))
        self.assertEqual(result["a-favore"][0][0], "regola")
        self.assertIn("manca la data", result["contrari"][0][1])
        self.assertEqual(result["lacune"], ("Manca la data.",))
