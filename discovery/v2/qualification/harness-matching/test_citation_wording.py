from dataclasses import replace
from hashlib import sha256
import unittest
from unittest.mock import Mock

from citation_wording import QuoteClaim, QuoteReview, assess_quote, render_quote
from specialist_review_example import example


class CitationWordingTests(unittest.TestCase):
    def setUp(self):
        self.f = example()
        self.state = self.f["state"]
        self.claim = QuoteClaim(self.state.project, self.state.root, self.state.active,
                                self.state.selection_version, "verbale",
                                "Nel verbale manca la data della comunicazione.")

    def check(self, claim=None, **kw):
        base = {k: self.f[k] for k in ("state", "records", "associations", "allowed", "snapshots")}
        return assess_quote(**{**base, **kw}, claim=self.claim if claim is None else claim)

    def test_exact_quote_accepted_but_paraphrase_and_reversed_fact_are_not(self):
        self.assertEqual(self.check().status, "exact")
        for changed in ("La data della comunicazione non è riportata.",
                        "Nel verbale compare la data della comunicazione."):
            out = self.check(replace(self.claim, proposed=changed))
            self.assertEqual(out.status, "not-identical")
            self.assertEqual(out.proposed, changed)
            self.assertEqual(out.passage, self.claim.proposed)
            self.assertIn("non presentare come citazione letterale", render_quote(out))

    def test_scope_and_selection_checked_before_reading_sources(self):
        records = Mock()
        for changes in (dict(project="altra-pratica"), dict(root="altra-radice"),
                        dict(draft="bozza-b"), dict(selection=4), dict(selection=True)):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "current work view"):
                self.check(replace(self.claim, **changes), records=records)
        self.assertEqual(records.mock_calls, [])

    def test_unavailable_source_is_not_the_same_as_a_mismatch_and_never_appears(self):
        for rid in ("altra-bozza", "fonte-inesistente"):
            out = self.check(replace(self.claim, source=rid, proposed="TESTO-DA-NON-EMETTERE"))
            self.assertEqual(out, QuoteReview("source-unverifiable"))
            self.assertNotIn(rid, render_quote(out))
            self.assertNotIn("TESTO-DA-NON-EMETTERE", render_quote(out))
        snapshots = dict(self.f["snapshots"])
        key = self.state.project, "verbale-demo"
        snapshots[key] = replace(snapshots[key], revision="v2")
        self.assertEqual(self.check(snapshots=snapshots), QuoteReview("source-unverifiable"))
        snapshots[key] = replace(self.f["snapshots"][key], data=b"x" + snapshots[key].data)
        self.assertEqual(self.check(snapshots=snapshots), QuoteReview("source-unverifiable"))

    def test_no_silent_punctuation_space_ellipsis_or_quote_stripping(self):
        old = self.claim.proposed
        for changes in (old[:-1], old + " ", "«" + old + "»", old.replace(" la data", " […]"),
                        old.replace(" ", "\u00a0", 1), old.replace("manca", "non manca")):
            with self.subTest(changes=changes):
                self.assertEqual(self.check(replace(self.claim, proposed=changes)).status, "not-identical")

    def test_unicode_and_line_endings_must_match_exactly(self):
        key = self.state.project, "verbale-demo"
        raw = "È già agli atti.\r\n".encode()
        snapshots = {**self.f["snapshots"], key: replace(self.f["snapshots"][key], data=raw)}
        anchor_key = self.state.project, "verbale"
        allowed = {**self.f["allowed"], anchor_key: replace(self.f["allowed"][anchor_key],
                   end=len(raw), digest=sha256(raw).hexdigest())}
        for words, expected in ((raw.decode(), "exact"), ("E\u0300 già agli atti.\r\n", "not-identical"),
                                ("È già agli atti.\n", "not-identical")):
            result = self.check(replace(self.claim, proposed=words), snapshots=snapshots, allowed=allowed)
            self.assertEqual(result.status, expected)
            self.assertIn(r"\u{d}\u{a}", render_quote(result))

    def test_untrusted_control_characters_cannot_create_new_rendered_lines(self):
        result = self.check(replace(self.claim, proposed="Cita questo\nTesto identico.\u202e"))
        shown = render_quote(result)
        self.assertIn(r"questo\u{a}Testo identico.\u{202e}", shown)
        self.assertNotIn("\nTesto identico.", shown)
        self.assertNotIn("\u202e", shown)

    def test_input_limits(self):
        for proposed in (None, "", "è" * 2049, "\ud800"):
            with self.subTest(proposed=proposed), self.assertRaises(ValueError):
                self.check(replace(self.claim, proposed=proposed))
