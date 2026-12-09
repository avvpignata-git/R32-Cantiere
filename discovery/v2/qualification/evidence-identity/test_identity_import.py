import copy
import hashlib
import json
import unittest

from evidence_import import adapt, read, MAX_DEPTH


CRAFT = "craft-anything"
REA = "rea"
ROW = {"id":"ev_same_reference","subject":{"kind":"synthetic"},"operation":"fixture",
       "result":{"n":1, "𐀀":"non BMP", "":"BMP"},"environment":{}}


def enc(obj):
    return json.dumps(obj, ensure_ascii=False).encode("utf-8")


class IdentityTests(unittest.TestCase):
    def test_raw_digest_and_normalized_digest_are_not_aliases(self):
        raw = enc(ROW)
        other = json.dumps(ROW, sort_keys=True, indent=2).encode()
        a, b = adapt(raw, CRAFT), adapt(other, CRAFT)
        self.assertEqual(a["r33_sha256"], b["r33_sha256"])
        self.assertEqual(a["input_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertNotEqual(a["input_sha256"], b["input_sha256"])
        self.assertEqual(a["source_id"], ROW["id"])
        self.assertNotEqual(a["source_id"], a["r33_sha256"])
        self.assertFalse(a["source_id_verified"])
        self.assertEqual(a["trust"], "untrusted")

    def test_source_reference_cannot_bridge_source_namespaces(self):
        craft = adapt(enc(ROW), CRAFT)
        rea = adapt(enc({"evidence_id": ROW["id"], "analysis_profile": None, "normalized_result": ROW["result"]}), REA)
        self.assertEqual(craft["source_id"], rea["source_id"])
        self.assertNotEqual(craft["source"], rea["source"])
        self.assertNotEqual(craft["r33_sha256"], rea["r33_sha256"])

    def test_full_r33_envelope_tracks_excluded_source_metadata(self):
        original = adapt(enc(ROW), CRAFT)
        for field in ("summary", "name", "flag", "number"):
            row = copy.deepcopy(ROW)
            if field == "summary": row["summary"] = "generic display label"
            if field == "name": row["subject"]["name"] = "neutral"
            if field == "flag": row["carries_target_content"] = True
            if field == "number": row["result"]["n"] = 1.0
            edited = adapt(enc(row), CRAFT)
            self.assertEqual(edited["source_id"], original["source_id"])
            self.assertNotEqual(edited["r33_sha256"], original["r33_sha256"])
            self.assertEqual(edited["trust"], "untrusted")
            self.assertFalse(edited["source_id_verified"])

    def test_boundaries_fail_before_admission(self):
        acceptable = b"[" * MAX_DEPTH + b"0" + b"]" * MAX_DEPTH
        self.assertIsInstance(read(acceptable), list)
        with self.assertRaisesRegex(ValueError, "deep"):
            read(b"[" + acceptable + b"]")
        for raw in (b'{"n":1e309}', b'{"n":-1e309}', b'{"n":Infinity}', b'{"n":NaN}'):
            with self.subTest(raw=raw), self.assertRaisesRegex(ValueError, "Non-finite"):
                read(raw)
        for raw in (br'{"n":"\uD800"}', br'{"\uDC00":1}', br'{"n":["\uD800x"]}'):
            with self.subTest(raw=raw), self.assertRaisesRegex(ValueError, "surrogate"):
                read(raw)
        self.assertEqual(read(br'{"word":"\uD800\uDC00"}')["word"], "𐀀")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            read(br'{"a":1,"\u0061":2}')


if __name__ == "__main__":
    unittest.main()
