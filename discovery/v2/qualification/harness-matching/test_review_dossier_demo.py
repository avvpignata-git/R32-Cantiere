from dataclasses import replace
from hashlib import sha256
import unittest

from docx_package_example import PLAIN, package
from review_dossier_demo import demo_inputs, dossier_demo, render_dossier


class ReviewDossierDemoTests(unittest.TestCase):
    def setUp(self):
        self.fixture = demo_inputs()
        self.job = self.fixture["job"]

    def render(self, **kw):
        return render_dossier(**{**self.fixture, **kw})

    def test_from_synthetic_word_to_single_human_review_readout(self):
        out = self.render()
        for sign in ("non approvata", "Testo non identico", "compare la data",
                     "manca la data", "Testo identico all’intero estratto",
                     "decisione umana necessaria", "ricerca: favorevole", "revisione: contrario",
                     "Procedura vigente: proc-v1", "Decisioni già approvate: decisione-vigente"):
            self.assertIn(sign, out)
        # Repeated operation on the same input produces the same readout.
        self.assertEqual(self.render(), out)

    def test_wrong_project_draft_or_selection_blocks_entire_readout(self):
        for changed in (dict(project="altra-pratica"), dict(draft="bozza-b"), dict(selection=4)):
            with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "not current"):
                self.render(job=replace(self.job, scope=replace(self.job.scope, **changed)))

    def test_foreign_or_stale_opinion_blocks_entire_readout(self):
        old = self.fixture["second"]
        for changed in (dict(task="altro-incarico"), dict(revision="rev-1"), dict(project="altro")):
            with self.subTest(changed=changed), self.assertRaisesRegex(ValueError, "current review"):
                self.render(second=replace(old, scope=replace(old.scope, **changed)))

    def test_identical_wording_does_not_make_another_package_the_reviewed_version(self):
        changed = package(body=PLAIN + PLAIN)
        with self.assertRaisesRegex(ValueError, "package changed"):
            self.render(document=changed)
        # Same fixture only with a newly and explicitly bound trusted local job.
        self.assertIn("Testo identico", self.render(document=changed,
                      job=replace(self.job, document_sha256=sha256(changed).hexdigest())))

    def test_source_has_to_be_current_and_addressed_in_the_opinions(self):
        snap = dict(self.fixture["snapshots"])
        key = self.job.scope.project, "verbale-demo"
        snap[key] = replace(snap[key], revision="v2")
        with self.assertRaisesRegex(ValueError, "sources unavailable"):
            self.render(snapshots=snap)
        with self.assertRaisesRegex(ValueError, "not addressed"):
            self.render(job=replace(self.job, citation_source="altra-bozza"))

    def test_entry_point_matches_and_does_not_change_trusted_state(self):
        state, blob = self.fixture["state"], self.fixture["document"]
        initial = sha256(blob).hexdigest()
        self.assertEqual(dossier_demo(), self.render())
        self.assertEqual(sha256(blob).hexdigest(), initial)
        self.assertEqual(state.approved_decisions, ("decisione-vigente",))
