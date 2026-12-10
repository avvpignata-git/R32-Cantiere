from dataclasses import replace
from hashlib import sha256
import unittest

from correction_handoff import explain_handoff, plan_correction
from correction_handoff_example import control_inputs
from docx_package_example import PLAIN, package
from review_choice_probe import ReviewChoice, current_binding


class CorrectionHandoffTests(unittest.TestCase):
    def setUp(self):
        self.inputs, self.reviewer, self.writer, self.registry, self.response = control_inputs()
        self.binding = self.response.binding

    def plan(self, **kw):
        base = dict(inputs=self.inputs, reviewer=self.reviewer, registry=self.registry,
                    response=self.response, writer=self.writer)
        return plan_correction(**{**base, **kw})

    def test_return_preserves_draft_and_names_only_the_verified_difference(self):
        out = self.plan()
        self.assertEqual(out.binding, self.binding)
        self.assertEqual(out.differing_views, ("before",))
        self.assertEqual(out.source_passage, "Nel verbale manca la data della comunicazione.")
        shown = explain_handoff(out)
        self.assertIn("nuova revisione", shown)
        self.assertIn("non assegnata", shown)
        self.assertIn("prima delle revisioni", shown)
        self.assertNotIn("con le revisioni", shown)
        self.assertEqual(current_binding(self.inputs), self.binding)

    def test_continue_is_not_permission_to_plan_correction(self):
        self.assertIsNone(self.plan(response=replace(self.response, choice="continue-review")))
        with self.assertRaises(ValueError):
            self.plan(response=replace(self.response, choice="approve"))

    def test_writer_must_be_distinct_and_local(self):
        s = self.binding.scope
        wrong = {**self.registry, ("altra-pratica", s.task, "demo-altro"): "writer"}
        for writer in (self.reviewer, "demo-altro"):
            with self.assertRaisesRegex(ValueError, "writer unavailable"):
                self.plan(writer=writer, registry=wrong)

    def test_changed_opinion_or_outdated_response_never_forms_plan(self):
        old = self.inputs["second"]
        changed = {**self.inputs, "second": replace(old, reason="Motivazione cambiata")}
        with self.assertRaisesRegex(ValueError, "dossier"):
            self.plan(inputs=changed)
        stale = replace(self.binding, scope=replace(self.binding.scope, revision="rev-1"))
        with self.assertRaisesRegex(ValueError, "dossier"):
            self.plan(response=replace(self.response, binding=stale))

    def test_no_discrepancy_no_citation_correction(self):
        document = package(body=PLAIN + PLAIN)
        current = {**self.inputs, "document": document, "job": replace(
            self.inputs["job"], document_sha256=sha256(document).hexdigest())}
        response = ReviewChoice(current_binding(current), "return-for-edit")
        with self.assertRaisesRegex(ValueError, "no quotation discrepancy"):
            self.plan(inputs=current, response=response)

    def test_inactive_or_outdated_source_not_exported(self):
        allowed = dict(self.inputs["snapshots"])
        key = self.binding.scope.project, "verbale-demo"
        allowed[key] = replace(allowed[key], revision="v2")
        with self.assertRaisesRegex(ValueError, "sources unavailable"):
            self.plan(inputs={**self.inputs, "snapshots": allowed})
