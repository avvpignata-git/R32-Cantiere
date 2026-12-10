import unittest

from citation_wording import QuoteClaim, assess_quote
from docx_quote_probe import paragraph_text
from specialist_review_example import example


class DocxQuoteProbeTests(unittest.TestCase):
    def test_paragraph_quote_split_into_runs_is_checked_against_source(self):
        raw = (b'<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
               b'<w:r><w:t xml:space="preserve">Nel verbale manca </w:t></w:r>'
               b'<w:r><w:t>la data della comunicazione.</w:t></w:r></w:p>')
        f = example()
        args = [f[k] for k in ("state", "records", "associations", "allowed", "snapshots")]
        s = f["state"]
        quote = QuoteClaim(s.project, s.root, s.active, s.selection_version, "verbale",
                           paragraph_text(raw))
        self.assertEqual(assess_quote(*args, quote).status, "exact")
