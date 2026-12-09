import json
import unittest
from evidence_import import adapt,MAX_BYTES

class EvidenceTests(unittest.TestCase):
    def test_rea_raw_and_envelope_identity(self):
        item={"evidence_id":"ev_fixture","analysis_profile":{"name":"offline"},"normalized_result":{"kind":"fixture"}}
        a=adapt(json.dumps(item).encode(),"rea")
        b=adapt(json.dumps({"structuredContent":item}).encode(),"rea")
        self.assertEqual(a["r33_sha256"],b["r33_sha256"])
        self.assertNotEqual(a["input_sha256"],b["input_sha256"])
        self.assertEqual(a["trust"],"untrusted")
    def test_portable_rea_static_profile_can_be_null(self):
        row=b'{"evidence_id":"ev_static","analysis_profile":null,"normalized_result":{"kind":"zip"}}'
        self.assertIsNone(adapt(row,"rea")["payload"]["analysis_profile"])
    def test_craft_order_and_target_taint(self):
        item={"id":"upstream-fixture","subject":{"kind":"synthetic"},"operation":"fixture","result":{"ß":2,"a":1},"environment":{}}
        before=adapt(json.dumps(item).encode(),"craft-anything")
        self.assertEqual(before["r33_sha256"],adapt(json.dumps(item,sort_keys=True).encode(),"craft-anything")["r33_sha256"])
        item["carries_target_content"]=True
        self.assertNotEqual(before["r33_sha256"],adapt(json.dumps(item).encode(),"craft-anything")["r33_sha256"])
        self.assertFalse(before["source_id_verified"])
    def test_fail_closed(self):
        for bad in (b'{"key":1,"key":2}', b'{"structuredContent":null}', b'{"isError":true}', b'{"n":NaN}', b" "*MAX_BYTES+b"{}", b"["*66+b"0"+b"]"*66):
            with self.subTest(bad=bad[:50]), self.assertRaises(ValueError):
                adapt(bad,"rea")
