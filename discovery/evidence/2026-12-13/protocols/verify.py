#!/usr/bin/env python3
"""A local MCP schema-and-passage probe; no server or external payload."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import unittest
from dataclasses import replace

from jsonschema import Draft202012Validator

source = Path(sys.argv.pop(1)).resolve()
schema_file = Path(sys.argv.pop(1))
raw = source.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == "5fbb554e53b8dc16679ddab86fd46d6acac1f773"
schema_bytes = schema_file.read_bytes()
assert hashlib.sha256(schema_bytes).hexdigest() == "ef70b61f99b6d2e5e3b46863822eab08dff6a45bedc7a08914e0e5b133f40203"
defs = json.loads(schema_bytes)["$defs"]
schema = lambda kind: Draft202012Validator({"$defs": defs, "$ref": "#/$defs/" + kind})
spec = importlib.util.spec_from_file_location("r33_pinned_source_anchor", source)
anchor = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = anchor
spec.loader.exec_module(anchor)

META = {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {}}
URI = "r33-synthetic://reference/ref-1"
REQ = {"jsonrpc":"2.0", "id":1, "method":"resources/read", "params":{"uri":URI,"_meta":META}}
CONTENT = "riservato prima\nLa prova è integra.\nriservato dopo\n".encode()
PASSAGE = "La prova è integra."
P = CONTENT.index(PASSAGE.encode())
SNAP = anchor.Snapshot("case-a", "memo", "v1", "utf8-file", CONTENT)
INDEX = {("case-a","ref-1"): anchor.Anchor("case-a","memo","v1",hashlib.sha256(CONTENT).hexdigest(),P,P+len(PASSAGE.encode()))}
def serve(req, host_scope, snapshot):
    schema("ReadResourceRequest").validate(req)
    # This fixture implements one mapping; URI or request metadata never sets project scope.
    if req["params"]["uri"] != URI:
        raise ValueError("unmapped fixture reference")
    text = anchor.resolve(host_scope, INDEX, {(host_scope,"memo"):snapshot}, "ref-1")
    return {"resultType":"complete","cacheScope":"private","ttlMs":0,
            "contents":[{"uri":URI,"mimeType":"text/plain","text":text}]}

class Contract(unittest.TestCase):
    def test_exact_quote_inside_valid_resource_result(self):
        result = serve(REQ, "case-a", SNAP)
        schema("ReadResourceResult").validate(result)
        self.assertEqual(result["contents"][0]["text"], PASSAGE)
        self.assertNotIn("riservato",json.dumps(result))
    def test_missing_version_metadata_invalid(self):
        altered = copy.deepcopy(REQ)
        del altered["params"]["_meta"]["io.modelcontextprotocol/protocolVersion"]
        self.assertFalse(schema("ReadResourceRequest").is_valid(altered))
    def test_legacy_shape_lacks_required_cache_fields_under_this_schema(self):
        result = serve(REQ, "case-a", SNAP)
        for key in ["cacheScope","ttlMs"]:
            altered = dict(result)
            del altered[key]
            self.assertFalse(schema("ReadResourceResult").is_valid(altered))
    def test_valid_wire_does_not_override_project(self):
        schema("ReadResourceRequest").validate(REQ)
        with self.assertRaisesRegex(ValueError, "anchor unavailable"):
            serve(REQ, "case-b", SNAP)
    def test_valid_wire_does_not_override_revision_or_digest(self):
        schema("ReadResourceRequest").validate(REQ)
        for snap in [replace(SNAP, revision="v2"),replace(SNAP,data=CONTENT+b"changed")]:
            with self.assertRaises(ValueError):
                serve(REQ, "case-a", snap)

unittest.main()
