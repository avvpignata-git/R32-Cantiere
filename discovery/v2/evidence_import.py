"""Offline R33 interchange for untrusted REA and Craft Anything result JSON."""
import argparse
import hashlib
import json
import math
from pathlib import Path

MAX_BYTES=1_048_576
MAX_DEPTH=64
PIN={
    "rea":"3c32c85c816da6833be62abdc0978d4b04b92879",
    "craft-anything":"214a5491f50eb2a5af3cb026bff88ed71fb0d979",
}

def _unicode_scalar_string(value):
    # JSON escape syntax alone does not guarantee interoperable Unicode.
    if not value.isascii():
        try:
            value.encode("utf-8")
        except UnicodeEncodeError as err:
            raise ValueError("Unpaired surrogate in evidence") from err

def _pairs(pairs):
    out={}
    for key,value in pairs:
        _unicode_scalar_string(key)
        if key in out:
            raise ValueError("Duplicate JSON key")
        out[key]=value
    return out

def _reject_constant(_):
    raise ValueError("Non-finite number")

def read(data):
    if len(data)>MAX_BYTES:
        raise ValueError("Payload too large")
    try:
        obj=json.loads(data.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_reject_constant)
        pending=[(obj,0)]
        while pending:
            value,depth=pending.pop()
            if depth>MAX_DEPTH:
                raise ValueError("Payload too deep")
            if isinstance(value,float) and not math.isfinite(value):
                raise ValueError("Non-finite number")
            if isinstance(value,str):
                _unicode_scalar_string(value)
            if isinstance(value,dict):
                pending.extend((v,depth+1) for v in value.values())
            elif isinstance(value,list):
                pending.extend((v,depth+1) for v in value)
        return obj
    except RecursionError as err:
        raise ValueError("Payload too deep") from err

def adapt(data, source):
    if source not in PIN:
        raise ValueError("Unsupported source")
    obj=read(data)
    if not isinstance(obj,dict):
        raise ValueError("Evidence must be an object")
    if source=="rea":
        if obj.get("isError") is True:
            raise ValueError("REA reported an error")
        obj=obj.get("structuredContent",obj)
        required=("evidence_id","analysis_profile","normalized_result")
        key="evidence_id"
    else:
        required=("id","subject","operation","result","environment")
        key="id"
    if not isinstance(obj,dict) or any(k not in obj for k in required):
        raise ValueError("Incomplete or failed evidence record")
    if not isinstance(obj[key],str) or not 1<=len(obj[key])<=128:
        raise ValueError("Invalid source identity")
    if source=="rea" and obj["analysis_profile"] is not None and not isinstance(obj["analysis_profile"],dict):
        raise ValueError("Invalid analysis profile")
    if source=="craft-anything" and (not isinstance(obj["subject"],dict) or not isinstance(obj["environment"],dict) or not isinstance(obj["operation"],str)):
        raise ValueError("Invalid craft evidence provenance")
    payload={"schema":"r33.t16.evidence.v1","source":source,"reference_revision":PIN[source],
             "source_id":obj[key],"trust":"untrusted","source_id_verified":False,"payload":obj}
    encoded=json.dumps(payload,ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(",",":")).encode()
    return dict(payload, r33_sha256=hashlib.sha256(encoded).hexdigest(),
                input_sha256=hashlib.sha256(data).hexdigest())

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",choices=PIN)
    parser.add_argument("file",type=Path)
    args=parser.parse_args()
    with args.file.open("rb") as f:
        out=adapt(f.read(MAX_BYTES+1),args.source)
    print(json.dumps(out,ensure_ascii=True,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
