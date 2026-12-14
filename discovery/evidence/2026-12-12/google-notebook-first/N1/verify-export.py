"""Read-only comparison of this public synthetic specimen; not a citation engine."""
from hashlib import sha256
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ref,plain,md,docx=map(Path,sys.argv[1:])
pieces=re.split(r"^## .*\[(B1|N1|C1)\]\n",ref.read_text(),flags=re.M)
source={k:v.strip() for k,v in zip(pieces[1::2],pieces[2::2])}
assert set(source)=={"B1","N1","C1"}
b,n,c=(source[k] for k in ("B1","N1","C1"))
t=plain.read_text(encoding="utf-8-sig")
assert [x for x in t.splitlines() if x.startswith(b) or x.startswith("[1] ")]==[b+"[1]","[1] "+n]
assert c not in t
m=md.read_text(encoding="utf-8")
assert re.findall(r"^"+re.escape(b)+r"\[\^([^\]]+)\][ ]*$",m,re.M)==["1"]
assert re.findall(r"^\[\^1\]:[ ]*(.*)$",m,re.M)==[n]
assert c not in m
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def parse(z,path):
    entry=z.getinfo(path)
    assert entry.file_size<=200_000
    raw=z.read(entry)
    assert b"\x00" not in raw and not re.search(br"<!(?:DOCTYPE|ENTITY)",raw,re.I)
    return ET.fromstring(raw)
def text(e):
    return "".join(x.text or "" for x in e.iter(W+"t"))
with ZipFile(docx) as z:
    assert len(set(z.namelist()))==len(z.namelist())
    assert not any("comment" in p.casefold() for p in z.namelist())
    root=parse(z,"word/document.xml")
    foot=parse(z,"word/footnotes.xml")
    body=[p for p in root.iter(W+"p") if text(p)==b]
    assert len(body)==1
    refs=list(body[0].iter(W+"footnoteReference"))
    assert len(refs)==1
    assert list(root.iter(W+"footnoteReference"))==refs
    note=[e for e in foot.iter(W+"footnote") if e.get(W+"id")==refs[0].get(W+"id")]
    assert len(note)==1 and note[0].get(W+"id")=="0" and text(note[0]).strip()==n
    assert c not in text(root) and c not in text(foot)
    assert not any(e.tag in {W+"commentRangeStart",W+"commentRangeEnd",W+"commentReference"} for e in root.iter())
for ext,p,anchor in [("TXT",plain,"[1]"),("MD",md,"[^1]"),("DOCX",docx,"w:footnoteReference id=0")]:
    print(ext,"B1=exact","N1=exact",anchor,"C1=absent",p.stat().st_size,sha256(p.read_bytes()).hexdigest(),sep="\t")
