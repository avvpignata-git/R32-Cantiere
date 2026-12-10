from dataclasses import replace
from hashlib import sha256
import unittest

from procedure_preview import Procedure, Proposal, preview


def example(old="Verifica elenco\nChiudi checklist", new=None):
    if new is None:
        new = "Verifica elenco\nSegnala gli allegati mancanti\nChiudi checklist"
    return (Procedure("studio-test", "controllo-allegati", "v2", old),
            Proposal("studio-test", "controllo-allegati", "v2",
                     sha256(old.encode()).hexdigest(), new))


class ProcedurePreviewTests(unittest.TestCase):
    def test_preview_identifies_changed_step_without_editing_baseline(self):
        old, proposed = example()
        result = preview(old, proposed)
        self.assertIn("Proposta non applicata", result)
        self.assertIn("+Segnala gli allegati mancanti\\n", result)
        self.assertEqual(old.text, "Verifica elenco\nChiudi checklist")
        self.assertIn(sha256(proposed.text.encode()).hexdigest(), result)
        self.assertEqual(result, preview(old, proposed))

    def test_declared_scope_identity_and_revision_are_not_authority(self):
        old, p = example()
        for change in (dict(scope="altra-pratica"), dict(identifier="altra-procedura"),
                       dict(base_revision="v1"), dict(scope="riga\nfalsa")):
            with self.subTest(change=change), self.assertRaises(ValueError) as error:
                preview(old, replace(p, **change))
            self.assertNotIn(list(change.values())[0], str(error.exception))

    def test_edited_baseline_at_same_revision_and_fake_digest_rejected(self):
        old, p = example()
        with self.assertRaisesRegex(ValueError, "base text changed"):
            preview(replace(old, text=old.text + "\n"), p)
        with self.assertRaisesRegex(ValueError, "base text changed"):
            preview(old, replace(p, base_sha256="0" * 64))

    def test_crlf_final_newline_and_bare_cr_stay_visible(self):
        old, p = example("Alfa\r\nBeta\nGamma\r", "Alfa\nBeta\nGamma")
        result = preview(old, p)
        for part in ("-Alfa\\r\\n", "+Alfa\\n", " Beta\\n", "-Gamma\\r", "+Gamma"):
            self.assertIn(part + "\n", result)
        old, p = example("Alfa", "Alfa\n")
        self.assertIn("-Alfa\n+Alfa\\n\n", preview(old, p))

    def test_escape_is_unambiguous_and_keeps_printable_italian(self):
        old, p = example("È pronto\rApprovato", "È pronto\\rApprovato\u202e\u2028\x1b")
        result = preview(old, p)
        self.assertIn("-È pronto\\rApprovato\n", result)
        self.assertIn("+È pronto\\\\rApprovato\\u{202E}\\u{2028}\\u{001B}\n", result)
        for ch in ("\r", "\u202e", "\u2028", "\x1b"):
            self.assertNotIn(ch, result)

    def test_empty_and_identity_are_different(self):
        old, p = example("Alfa\n", "")
        self.assertIn("-Alfa\\n", preview(old, p))
        self.assertNotIn("Nessuna differenza", preview(old, p))
        self.assertIn("Nessuna differenza nei byte UTF-8.", preview(old, replace(p, text=old.text)))
        old, p = example("", "")
        self.assertIn("Nessuna differenza", preview(old, p))

    def test_limits_are_byte_and_line_based(self):
        old, p = example()
        for bad in ("é" * 4097, "\n" * 257, "\n" * 256 + "x", "\ud800", None):
            with self.subTest(bad_type=type(bad)), self.assertRaises(ValueError):
                preview(old, replace(p, text=bad))
        self.assertIn("+", preview(old, replace(p, text="é" * 4096)))
        self.assertIn("+", preview(old, replace(p, text="\n" * 256)))

    def test_diff_agrees_with_independent_byte_equality_for_unicode_and_endings(self):
        selected = ("", "é", "e\u0301", "é\r", "é\n", "é\r\n", "é\\r\\n",
                    "é\u2028", "é\x00", "\n\n")
        for a in selected:
            for b in selected:
                old, p = example(a, b)
                same = "Nessuna differenza" in preview(old, p)
                self.assertEqual(same, a.encode() == b.encode())


if __name__ == "__main__":
    unittest.main()
