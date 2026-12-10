import unittest

from citation_wording import is_verbatim
from specialist_review_example import example


class CitationWordingTests(unittest.TestCase):
    def test_exact_quote_accepted_but_paraphrase_and_reversed_fact_are_not(self):
        conf = example()
        args = [conf[k] for k in ("state", "records", "associations", "allowed", "snapshots")]
        self.assertTrue(is_verbatim(*args, "verbale", "Nel verbale manca la data della comunicazione."))
        self.assertFalse(is_verbatim(*args, "verbale", "La data della comunicazione non è riportata."))
        self.assertFalse(is_verbatim(*args, "verbale", "Nel verbale compare la data della comunicazione."))
