import hashlib
import unittest

from source_anchor import exact_passage


class AnchorTests(unittest.TestCase):
    def test_exact_quote_and_changed_version(self):
        data = "inizio\nÈ la fonte.\nfine\n".encode()
        digest = hashlib.sha256(data).hexdigest()
        start = len(b"inizio\n")
        end = start + len("È la fonte.".encode())
        self.assertEqual(exact_passage(data, digest, start, end), "È la fonte.")
        with self.assertRaises(ValueError):
            exact_passage(data.replace(b"fonte", b"prova"), digest, start, end)
