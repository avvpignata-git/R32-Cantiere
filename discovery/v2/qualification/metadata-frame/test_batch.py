import json
import os
from pathlib import Path
import re
import stat
import tempfile
import unittest

from batch import encode_batch, publish, MAX_RECORDS, MAX_TOTAL_BYTES

CRAFT = b'{"id":"SYNTHETIC_OMIT_ID","subject":{"name":"SYNTHETIC_OMIT_NAME"},"operation":"SYNTHETIC_OMIT_OP","result":{"body":"SYNTHETIC_OMIT_BODY"},"environment":{}}'
REA = b'{"evidence_id":"SYNTHETIC_OMIT_ID","analysis_profile":null,"normalized_result":{"body":"SYNTHETIC_OMIT_REA"}}'
C = (CRAFT, "craft-anything")
R = (REA, "rea")
EXE = Path(os.environ["R33_SNAPSHOT_CLI"]).resolve(strict=True)


def entries(raw):
    return json.loads(json.loads(raw)["content"])


class TestBatch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.path = self.directory / "frame.json"

    def test_two_sources_with_same_claim_stay_distinct_without_source_text(self):
        proposed = publish([C, R], 1, EXE, self.path)
        self.assertEqual(self.path.read_bytes(), proposed)
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode) & 0o077, 0)
        self.assertNotIn(b"SYNTHETIC_OMIT_", proposed)
        refs = entries(proposed)
        self.assertEqual({i["source"] for i in refs}, {"rea", "craft-anything"})
        self.assertEqual(len({i["local_id"] for i in refs}), 2)
        for i in refs:
            self.assertTrue(re.fullmatch(r"r33-[0-9a-f]{64}", i["local_id"]))
            self.assertEqual(i["trust"], "untrusted")
            self.assertFalse(i["source_id_verified"])
            self.assertTrue(re.fullmatch(r"[0-9a-f]{40}", i["reference_revision"]))
            self.assertNotIn("source_id", i)

    def test_exact_repeats_fold_but_raw_representations_remain_distinct(self):
        formatted = (json.dumps(json.loads(CRAFT), sort_keys=True, indent=2).encode(), C[1])
        enc = encode_batch([C, C, formatted, R], 1)
        self.assertEqual(enc, encode_batch([R, formatted, C], 1))
        refs = {row["source"]: row for row in entries(enc)}
        self.assertEqual(len(refs["craft-anything"]["artifact_sha256s"]), 2)
        self.assertEqual(len(refs["rea"]["artifact_sha256s"]), 1)

    def test_differing_payload_is_another_local_reference(self):
        other = (CRAFT.replace(b"OMIT_BODY", b"OMIT_BODY_2"), C[1])
        refs = entries(encode_batch([C, other], 1))
        self.assertEqual(len(refs), 2)
        self.assertNotEqual(refs[0]["local_id"], refs[1]["local_id"])

    def test_single_bad_item_rejects_whole_batch(self):
        old = publish([C], 1, EXE, self.path)
        for bad in ((CRAFT[:-1], C[1]), (b"{}", R[1]), (REA, "unknown")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                publish([R, bad], 2, EXE, self.path)
            self.assertEqual(self.path.read_bytes(), old)
        missing = self.directory / "will-not-create"
        with self.assertRaises(ValueError):
            publish([R, (REA[:-1], R[1])], 2, EXE, missing)
        self.assertFalse(missing.exists())

    def test_count_total_bytes_and_generation_limits(self):
        for records,gen in [([],1),([R]*(MAX_RECORDS+1),1),([R],0),([R],True),([R],1<<64)]:
            with self.subTest(n=len(records),gen=gen), self.assertRaises(ValueError):
                encode_batch(records,gen)
        padded = (REA + b" " * (MAX_TOTAL_BYTES//2 - len(REA)), R[1])
        with self.assertRaisesRegex(ValueError, "Oversized evidence batch"):
            encode_batch([padded, padded, padded], 1)
        self.assertEqual(len(entries(encode_batch([R]*MAX_RECORDS, 1))), 1)

    def test_publish_failure_does_not_replace_old_snapshot(self):
        old = publish([C], 1, EXE, self.path)
        # A destination that is already an open directory forces failure; no raw alias is used.
        bad_path = self.directory / "destination-directory"
        bad_path.mkdir()
        (bad_path / "existing").write_bytes(b"untouched")
        with self.assertRaisesRegex(RuntimeError, r"failed: 1"):
            publish([R], 2, EXE, bad_path)
        self.assertEqual((bad_path / "existing").read_bytes(), b"untouched")
        self.assertEqual(self.path.read_bytes(), old)

    def test_successful_publish_replaces_prior_generation(self):
        old = publish([C], 1, EXE, self.path)
        new = publish([R], 2, EXE, self.path)
        self.assertNotEqual(old, new)
        self.assertEqual(self.path.read_bytes(), new)
        self.assertEqual(json.loads(new)["generation"], 2)


if __name__ == "__main__":
    unittest.main()
