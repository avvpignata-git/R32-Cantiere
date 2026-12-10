from dataclasses import replace
from hashlib import sha256
import unittest

from docx_package_example import package
from review_choice_probe import ReviewChoice, current_binding, explain, verify_choice
from review_dossier_demo import demo_inputs, render_dossier


class ReviewChoiceProbeTests(unittest.TestCase):
    def setUp(self):
        self.inputs = demo_inputs()
        self.scope = self.inputs["job"].scope
        self.register = {(self.scope.project, self.scope.task, "demo-revisore"): "human-reviewer",
                         (self.scope.project, self.scope.task, "demo-redattore"): "writer",
                         ("altra-pratica", self.scope.task, "demo-altro"): "human-reviewer"}
        self.original = ReviewChoice(current_binding(self.inputs), "return-for-edit")

    def verify(self, candidate=None, **kw):
        args = {"inputs": self.inputs, "reviewer": "demo-revisore", "registry": self.register,
                "candidate": self.original if candidate is None else candidate}
        return verify_choice(**{**args, **kw})

    def test_receipt_only_matches_the_reviewed_dossier(self):
        self.assertEqual(self.verify().choice, "return-for-edit")
        original = self.inputs["second"]
        changed = {**self.inputs, "second": replace(original, reason="Motivazione riveduta.")}
        self.assertNotEqual(current_binding(changed).dossier_sha256, self.original.binding.dossier_sha256)
        with self.assertRaisesRegex(ValueError, "dossier, document or scope changed"):
            self.verify(inputs=changed)

    def test_new_package_with_identical_visible_dossier_needs_a_new_response(self):
        new = package(extra=(("word/header1.xml", "Dati sintetici non mostrati"),))
        changed = {**self.inputs, "document": new,
                   "job": replace(self.inputs["job"], document_sha256=sha256(new).hexdigest())}
        self.assertEqual(render_dossier(changed["job"], changed["document"],
                         **{k: v for k, v in changed.items() if k not in ("job", "document")}),
                         render_dossier(self.inputs["job"], self.inputs["document"],
                         **{k: v for k, v in self.inputs.items() if k not in ("job", "document")}))
        with self.assertRaisesRegex(ValueError, "document"):
            self.verify(inputs=changed)

    def test_wrong_role_or_case_cannot_validate(self):
        for viewer in ("demo-redattore", "demo-altro", "inesistente"):
            with self.subTest(viewer=viewer), self.assertRaisesRegex(ValueError, "reviewer unavailable"):
                self.verify(reviewer=viewer)

    def test_forged_scope_or_old_selection_does_not_match(self):
        for change in (dict(revision="rev-1"), dict(selection=2), dict(project="altro"),
                       dict(task="non-corrisponde"), dict(selection=True)):
            candidate = replace(self.original, binding=replace(self.original.binding,
                                scope=replace(self.scope, **change)))
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.verify(candidate)

    def test_continue_is_not_approval_and_neither_choice_changes_document(self):
        initial = sha256(self.inputs["document"]).hexdigest()
        for choice in ("return-for-edit", "continue-review"):
            receipt = self.verify(replace(self.original, choice=choice))
            self.assertIn("Bozza non approvata", explain(receipt))
            self.assertEqual(receipt.choice, choice)
        self.assertEqual(current_binding(self.inputs).document_sha256, initial)
        self.assertEqual(self.inputs["state"].approved_decisions, ("decisione-vigente",))

    def test_approval_and_malformed_binding_refused(self):
        with self.assertRaisesRegex(ValueError, "invalid review response"):
            self.verify(replace(self.original, choice="approve"))
        with self.assertRaisesRegex(ValueError, "invalid review binding"):
            self.verify(replace(self.original, binding=replace(
                self.original.binding, dossier_sha256="xy")))
