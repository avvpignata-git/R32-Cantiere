"""Compare compiled craft-codepage tables with named public mapping files; no tables written."""
import hashlib
from pathlib import Path
import re
import sys

CPAGES=(437,720,737,775,850,852,855,857,860,861,863,864,865,866,869)
rows=Path(sys.argv[1]).read_text().splitlines()
got={}
for line in rows:
    page,*values=(int(t,16) for t in line.split())
    if page in got or len(values)!=128:
        raise ValueError("unexpected dump")
    got[page]=values
if set(got)!=set(CPAGES):
    raise ValueError("unexpected table inventory")

def read_mapping(path):
    raw=path.read_bytes()
    rows={}
    for line in raw.decode("ascii").rstrip("\r\n").removesuffix("\x1a").splitlines():
        bits=line.split("#",1)[0].split()
        if not bits:
            continue
        if len(bits)>2 or not re.fullmatch(r"0x[0-9a-fA-F]{2}",bits[0]):
            raise ValueError("unexpected mapping index")
        offset=int(bits[0],16)
        if offset in rows:
            raise ValueError("duplicate mapping index")
        rows[offset]=int(bits[1],16) if len(bits)==2 else 0xfffd
    return [rows[x] for x in range(128,256)],hashlib.sha256(raw).hexdigest()

print("page\tcomparator\tmatch\tdifferent_offsets_hex\tcomparator_sha256")
for p in CPAGES:
    if p==720:
        expected=list(map(ord,bytes(range(128,256)).decode("cp720")))
        digest="-"
        source=f"Python {sys.version.split()[0]} cp720"
    else:
        source=f"CP{p}.TXT"
        expected,digest=read_mapping(Path(sys.argv[2])/f"CP{p}.txt")
    offsets=[i+128 for i,(a,b) in enumerate(zip(got[p],expected)) if a!=b]
    print(p,source,128-len(offsets),",".join(f"{i:02X}" for i in offsets) or "-",digest,sep="\t")
