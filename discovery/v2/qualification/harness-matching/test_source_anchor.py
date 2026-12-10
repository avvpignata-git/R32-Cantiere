import hashlib
import unittest
from dataclasses import replace

from source_anchor import Anchor, Snapshot, resolve


class AnchorTests(unittest.TestCase):
    def setUp(self):
        data = "inizio riservato\nÈ la fonte.\nfine riservata\n".encode()
        key = ("progetto-a", "memo")
        self.snap = Snapshot(*key, "v1", "utf8-file", data)
        self.anchor = Anchor(*key, "v1", hashlib.sha256(data).hexdigest(), 17, 29)
        self.allowed = {("progetto-a", "ref-1"): self.anchor}
        self.snapshots = {key: self.snap}

    def show(self, ref="ref-1", project="progetto-a", *, snap=None, anchor=None):
        allowed = self.allowed if anchor is None else {("progetto-a", "ref-1"): anchor}
        snapshots = self.snapshots if snap is None else {("progetto-a", "memo"): snap}
        return resolve(project, allowed, snapshots, ref)

    def test_exact_quote_only_two_mock_transports(self):
        # Distinct stub transports normalize to an opaque ID, nothing else.
        for ref in ({"reference": "ref-1"}["reference"], ("citation", "ref-1")[1]):
            with self.subTest(ref=ref):
                self.assertEqual(self.show(ref), "È la fonte.")

    def test_changed_bytes_at_same_metadata(self):
        with self.assertRaisesRegex(ValueError, "not valid"):
            self.show(snap=replace(self.snap, data=self.snap.data.replace(b"fonte", b"prova")))

    def test_new_revision_even_if_bytes_match(self):
        with self.assertRaisesRegex(ValueError, "version unavailable"):
            self.show(snap=replace(self.snap, revision="v2"))

    def test_scope_and_wrong_snapshot_key_metadata(self):
        for project in ("progetto-b", "progetto-a"):
            with self.subTest(project=project), self.assertRaises(ValueError):
                self.show(project=project, snap=replace(self.snap, project="progetto-b"))
        with self.assertRaises(ValueError):
            self.show(snap=replace(self.snap, document="other"))
        with self.assertRaises(ValueError):
            self.show(anchor=replace(self.anchor, project="progetto-b"))

    def test_unknown_reference_and_object_not_interpreted_as_path(self):
        for ref in ("memo", "../memo", "", "a" * 129, {"id": "ref-1", "path": "memo"}):
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                self.show(ref)

    def test_invalid_span_and_type(self):
        for start, end in ((-1, 2), (5, 5), (1, 999), (False, 1), (18, 29), (17, 18)):
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                self.show(anchor=replace(self.anchor, start=start, end=end))

    def test_limits_and_invalid_utf8_outside_passage(self):
        for data, end in ((b"x" * 65537, 1), (b"x" * 4097, 4097), (b"x\xff", 1)):
            with self.subTest(length=len(data), end=end), self.assertRaises(ValueError):
                self.show(snap=replace(self.snap, data=data), anchor=replace(
                    self.anchor, start=0, end=end, digest=hashlib.sha256(data).hexdigest()))

    def test_page_anchor_not_accepted_as_utf8_file(self):
        with self.assertRaisesRegex(ValueError, "version unavailable"):
            self.show(snap=replace(self.snap, kind="pdf-page"))
