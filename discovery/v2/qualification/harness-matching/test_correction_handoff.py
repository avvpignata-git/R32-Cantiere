from dataclasses import replace
import unittest

from correction_handoff import plan_correction
from review_choice_probe import ReviewChoice, current_binding
from review_dossier_demo import demo_inputs


class CorrectionHandoffTests(unittest.TestCase):
    def test_plan_requires_return_and_does_not_edit_draft(self):
        inputs = demo_inputs()
        binding = current_binding(inputs)
        r = "demo-revisore"
        register = {(binding.scope.project, binding.scope.task, r): "human-reviewer"}
        response = ReviewChoice(binding, "return-for-edit")
        planned = plan_correction(inputs, r, register, response)
        self.assertEqual(planned.document_sha256, binding.document_sha256)
        self.assertEqual((planned.project, planned.draft), (binding.scope.project, binding.scope.draft))
        self.assertIsNone(plan_correction(inputs, r, register,
                                          replace(response, choice="continue-review")))
        self.assertEqual(current_binding(inputs), binding)
