import unittest

from docx_quote_example import NS, PLAIN, REVISIONS, claim_for, paragraph
from docx_quote_probe import paragraph_text


class DocxQuoteProbeTests(unittest.TestCase):
    def test_runs_are_joined_without_adding_spaces(self):
        for view in ("before", "after"):
            self.assertEqual(claim_for(PLAIN, view).status, "exact")
        self.assertEqual(paragraph_text(paragraph(
            b'<w:r><w:t>inter</w:t><w:t>rotto</w:t></w:r>'), view="after"), "interrotto")

    def test_tracked_replacement_changes_exact_quote_verdict(self):
        before, after = claim_for(REVISIONS, "before"), claim_for(REVISIONS, "after")
        self.assertEqual((before.status, before.proposed), (
            "not-identical", "Nel verbale compare la data della comunicazione."))
        self.assertEqual((after.status, after.proposed), (
            "exact", "Nel verbale manca la data della comunicazione."))
        self.assertEqual(before.passage, after.passage)

    def test_space_entities_and_unicode_preserved(self):
        text = '<w:r><w:t xml:space="preserve">  È &amp; già </w:t></w:r>'.encode()
        self.assertEqual(paragraph_text(paragraph(text), view="before"), "  È & già ")
        with self.assertRaisesRegex(ValueError, "ambiguous boundary space"):
            paragraph_text(paragraph(b"<w:r><w:t> spazio </w:t></w:r>"), view="before")

    def test_fields_notes_moves_and_formatting_refused_not_stripped(self):
        for raw in (b"<w:r><w:instrText>PAGE</w:instrText></w:r>",
                    b'<w:r><w:footnoteReference w:id="1"/></w:r>',
                    b"<w:moveFrom><w:r><w:t>A</w:t></w:r></w:moveFrom>",
                    b"<w:r><w:drawing/></w:r>",
                    b"<w:pPr><w:rPr><w:del/></w:rPr></w:pPr><w:r><w:t>A</w:t></w:r>",
                    b"<w:r><w:rPr/><w:t>A</w:t></w:r>"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                paragraph_text(paragraph(raw), view="after")

    def test_unsupported_content_in_hidden_revision_also_refused(self):
        for view, raw in (
            ("after", b"<w:del><w:r><w:instrText>X</w:instrText></w:r></w:del>"),
            ("before", b"<w:ins><w:del><w:r><w:delText>X</w:delText></w:r></w:del></w:ins>")):
            with self.assertRaises(ValueError):
                paragraph_text(paragraph(raw + b"<w:r><w:t>A</w:t></w:r>"), view=view)

    def test_invalid_framing_mixed_text_size_and_missing_view_refused(self):
        for raw in (b"\xff", b"<!DOCTYPE p>" + PLAIN, b"<?xml version='1.0'?>" + PLAIN,
                    paragraph(b"fuori<w:r><w:t>A</w:t></w:r>"),
                    paragraph(b"<w:r><w:t>A</w:t></w:r>coda"),
                    paragraph(b"<w:r><w:t>A</w:t></w:r>" * 129),
                    paragraph(b"<w:r><w:t>" + b"x" * 8192 + b"</w:t></w:r>"),
                    b"<w:document xmlns:w='" + NS + b"'/>"):
            with self.subTest(raw=raw[:90]), self.assertRaises(ValueError):
                paragraph_text(raw, view="after")
        for view in ("auto", None, True):
            with self.assertRaisesRegex(ValueError, "explicit view"):
                paragraph_text(PLAIN, view=view)
