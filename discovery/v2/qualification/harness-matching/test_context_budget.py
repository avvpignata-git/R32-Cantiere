import copy
import unittest

from context_budget import LAYERS, encoded, select_context


def layers():
    return {k: {"scope": "studio" if i < 3 else "demo-a", "revision": "v2",
                "text": f"Regola R33: campo {k} da conservare. È attivo."}
            for i, k in enumerate(LAYERS)}


def item(id="opt-a", project="demo-a", approved=True, priority=10, abstract="Contenuto facoltativo"):
    return locals()


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.required = layers()
        base, _ = select_context("demo-a", self.required, [], 4096)
        self.base = len(encoded(base))

    def test_limit_exact_and_under(self):
        p, a = select_context("demo-a", self.required, [item()], self.base)
        self.assertEqual(len(encoded(p)), self.base)
        self.assertEqual(a["omitted_for_budget"], ["opt-a"])
        p, a = select_context("demo-a", self.required, [item()], self.base - 1)
        self.assertIsNone(p)
        self.assertEqual(a["status"], "mandatory_does_not_fit")

    def test_all_seven_layers_and_revisions_retained(self):
        p, _ = select_context("demo-a", self.required, [], 4096)
        self.assertEqual([x["layer"] for x in p["layers"]], list(LAYERS))
        self.assertEqual([x["revision"] for x in p["layers"]], ["v2"] * 7)
        self.assertEqual(p["layers"][-1]["text"], self.required["current_task"]["text"])

    def test_excluded_ids_and_text_never_leave_as_packet_or_audit(self):
        p, audit = select_context("demo-a", self.required,
                                  [item(id="other-project", project="demo-b", abstract="OTHER"),
                                   item(id="not-cleared", approved=False, abstract="NOT_CLEARED")], 4096)
        self.assertEqual(audit["not_eligible_count"], 2)
        for marker in (b"other-project", b"OTHER", b"not-cleared", b"NOT_CLEARED"):
            self.assertNotIn(marker, encoded([p, audit]))

    def test_order_and_tracked_omission(self):
        rows = [item(id="large", priority=1, abstract="⚖" * 250),
                item(id="b"), item(id="a")]
        single, _ = select_context("demo-a", self.required, [rows[1]], 4096)
        cap = len(encoded(single))
        a = select_context("demo-a", self.required, rows, cap)
        b = select_context("demo-a", self.required, list(reversed(rows)), cap)
        self.assertEqual(a, b)
        self.assertEqual(a[0]["optional_abstracts"][0]["id"], "a")
        self.assertEqual(a[1]["omitted_for_budget"], ["large", "b"])

    def test_utf8_is_bytes_not_characters(self):
        x = item(abstract="⚖è")
        p, _ = select_context("demo-a", self.required, [x], 4096)
        cap = len(encoded(p))
        self.assertGreater(cap, len(encoded(p).decode("utf-8")))
        self.assertEqual(select_context("demo-a", self.required, [x], cap)[0], p)
        self.assertFalse(select_context("demo-a", self.required, [x], cap - 1)[0]["optional_abstracts"])

    def test_wrong_required_scope_or_missing_layer_refused(self):
        for k in LAYERS:
            other = copy.deepcopy(self.required)
            other[k]["scope"] = "demo-b"
            with self.assertRaises(ValueError):
                select_context("demo-a", other, [], 4096)
        other = dict(self.required); del other["issue"]
        with self.assertRaises(ValueError):
            select_context("demo-a", other, [], 4096)

    def test_duplicate_identity_and_false_like_approval_refused(self):
        for rows in ([item(), item()], [item(approved=1)], [item(priority=True)]):
            with self.assertRaises(ValueError):
                select_context("demo-a", self.required, rows, 4096)
