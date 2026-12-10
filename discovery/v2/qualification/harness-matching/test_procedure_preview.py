import unittest

from procedure_preview import Procedure, preview


class ProcedurePreviewTests(unittest.TestCase):
    def test_preview_identifies_changed_step_without_editing_baseline(self):
        old = Procedure("controllo-allegati", "v2", "Verifica elenco\nChiudi checklist")
        new = "Verifica elenco\nSegnala gli allegati mancanti\nChiudi checklist"
        result = preview(old, expected_revision="v2", proposed_text=new)
        self.assertIn("Proposta non applicata", result)
        self.assertIn("+Segnala gli allegati mancanti", result)
        self.assertEqual(old.text, "Verifica elenco\nChiudi checklist")
        with self.assertRaisesRegex(ValueError, "revision changed"):
            preview(old, expected_revision="v1", proposed_text=new)
