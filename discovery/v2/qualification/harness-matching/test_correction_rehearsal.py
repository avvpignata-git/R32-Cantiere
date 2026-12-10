from dataclasses import replace
from hashlib import sha256
import unittest

from correction_rehearsal import demo_inputs, return_to_review
from docx_package_example import PLAIN, REVISIONS, package
from review_choice_probe import current_binding, verify_choice


class CorrectionRehearsalTests(unittest.TestCase):
    def setUp(self):
        self.input = demo_inputs()
        self.old = self.input["old"]

    def run_demo(self, **kw):
        return return_to_review(**{**self.input, **kw})

    def test_independently_supplied_draft_reenters_review_unapproved(self):
        start = sha256(self.old["document"]).hexdigest()
        result, new = self.run_demo()
        self.assertNotEqual(result.old_sha256, result.new_sha256)
        self.assertEqual(result.old_sha256, start)
        self.assertEqual(sha256(self.old["document"]).hexdigest(), start)
        self.assertEqual(result.new_citation_statuses, ("exact", "exact"))
        self.assertEqual(result.approval, "not-approved")
        self.assertIn("bozza: non approvata", result.new_review)
        self.assertIn("resta da valutare il peso", result.new_review)
        self.assertNotIn("resta da valutare il peso", result.old_review)
        self.assertEqual(self.old["job"].scope.revision, "rev-2")
        self.assertEqual(new["job"].scope.revision, "rev-3")

    def test_old_review_response_does_not_authorize_new_dossier(self):
        _, new = self.run_demo()
        with self.assertRaisesRegex(ValueError, "dossier"):
            verify_choice(new, self.input["reviewer"], self.input["registry"],
                          self.input["response"])
        self.assertEqual(current_binding(self.old), self.input["response"].binding)

    def test_old_opinion_foreign_opinion_and_same_version_are_not_reused(self):
        first, second = self.input["opinions"]
        for outdated in (self.old["second"], replace(second, scope=replace(second.scope, project="altro"))):
            with self.assertRaisesRegex(ValueError, "current review"):
                self.run_demo(opinions=(first, outdated))
        with self.assertRaisesRegex(ValueError, "new review revision"):
            self.run_demo(next_revision="rev-2")
        with self.assertRaisesRegex(ValueError, "original draft"):
            self.run_demo(supplied=self.old["document"])

    def test_source_unavailable_is_distinct_from_citation_still_different(self):
        changed = package(body=PLAIN + REVISIONS,
                          extra=(("word/header1.xml", "nuovo allegato fittizio"),))
        result, _ = self.run_demo(supplied=changed)
        self.assertEqual(result.new_citation_statuses, ("not-identical", "exact"))
        self.assertIn("Testo non identico", result.new_review)
        scope = self.old["job"].scope
        key = scope.project, "verbale-demo"
        stale = {**self.old["snapshots"],
                 key: replace(self.old["snapshots"][key], revision="v2")}
        with self.assertRaisesRegex(ValueError, "sources unavailable"):
            self.run_demo(supplied=changed, snapshots=stale)

    def test_no_return_for_edit_no_round_trip(self):
        with self.assertRaisesRegex(ValueError, "did not request correction"):
            self.run_demo(response=replace(self.input["response"], choice="continue-review"))
