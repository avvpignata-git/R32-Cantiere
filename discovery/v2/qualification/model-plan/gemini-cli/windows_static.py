"""Inspect pinned Windows releases without executing them, on any Python host."""
from pathlib import Path
import hashlib
import json
import struct
import sys

w=Path(sys.argv[1])
rows=[]
for key, expected_machine in (("windows_amd64",0x8664),("windows_arm64",0xaa64)):
    meta=json.loads((w/f"{key}.json").read_bytes())
    f=w/f"{key}.exe"
    with f.open("rb") as h:
        if hashlib.file_digest(h,"sha512").hexdigest()!=meta["sha512"]:
            raise ValueError(f"{key}: release digest mismatch")
        h.seek(0)
        if h.read(2)!=b"MZ":
            raise ValueError("not a PE file")
        h.seek(0x3c)
        pe=struct.unpack("<I", h.read(4))[0]
        if pe>f.stat().st_size-160:
            raise ValueError("invalid PE offset")
        h.seek(pe)
        if h.read(4)!=b"PE\0\0":
            raise ValueError("invalid PE signature")
        machine=struct.unpack("<H",h.read(2))[0]
        h.seek(pe+24)
        if machine!=expected_machine or struct.unpack("<H",h.read(2))[0]!=0x20b:
            raise ValueError("unexpected machine or PE32+ header")
        h.seek(pe+24+112+4*8)
        offset,n=struct.unpack("<II",h.read(8))
        cert=bool(offset and n>=8 and offset+n<=f.stat().st_size)
        if cert:
            h.seek(offset)
            csize,rev,ctype=struct.unpack("<IHH",h.read(8))
            if not (8<csize<=n and rev==0x200 and ctype==2):
                raise ValueError("unexpected certificate record")
            (w/f"{key}-authenticode.p7b").write_bytes(h.read(csize-8))
    rows.append({"target":key,"vendor_version":meta["version"],"machine_hex":hex(machine),
                 "bytes":f.stat().st_size,"vendor_sha512_match":True,
                 "embedded_pkcs7_present":cert,"windows_executed":False,"authenticode_trust_verified":False})
print(json.dumps(rows,indent=2))
