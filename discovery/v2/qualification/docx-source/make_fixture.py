"""A synthetic revision and a note with the same wording, in distinct parts."""
import hashlib
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml"
AUTHOR = "Prova"
OUT = Path(sys.argv[1])

body = f'''<w:document xmlns:w="{W}"><w:body><w:p>
<w:r><w:t xml:space="preserve">Il termine è di </w:t></w:r>
<w:del w:id="1" w:author="{AUTHOR}"><w:r><w:delText>trenta giorni</w:delText></w:r></w:del>
<w:ins w:id="2" w:author="{AUTHOR}"><w:r><w:t>quindici giorni</w:t></w:r></w:ins>
<w:r><w:footnoteReference w:id="1"/></w:r></w:p><w:sectPr/></w:body></w:document>'''
note = f'''<w:footnotes xmlns:w="{W}"><w:footnote w:id="1"><w:p>
<w:r><w:t>quindici giorni</w:t></w:r></w:p></w:footnote></w:footnotes>'''
def link(kind, target):
    return f'<Relationships xmlns="{PKG}"><Relationship Id="rId1" Type="{REL}/{kind}" Target="{target}"/></Relationships>'
parts = {
    "[Content_Types].xml": f'<Types xmlns="{CT}"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="{MIME}.document.main+xml"/><Override PartName="/word/footnotes.xml" ContentType="{MIME}.footnotes+xml"/></Types>',
    "_rels/.rels": link("officeDocument", "word/document.xml"),
    "word/document.xml": body,
    "word/_rels/document.xml.rels": link("footnotes", "footnotes.xml"),
    "word/footnotes.xml": note,
}
with zipfile.ZipFile(OUT, "w") as archive:
    for name, payload in parts.items():
        archive.writestr(zipfile.ZipInfo(name, (2026, 12, 11, 0, 0, 0)), payload)
with zipfile.ZipFile(OUT) as archive:
    assert archive.testzip() is None
    get = lambda part: ET.fromstring(archive.read(part))
    doc = get("word/document.xml")
    notes = get("word/footnotes.xml")
    rels = get("word/_rels/document.xml.rels")
    ns = {"w": W}
    p = doc.find("./w:body/w:p", ns)
    prefix = p.find("./w:r/w:t", ns).text
    before = prefix + p.find("./w:del/w:r/w:delText", ns).text
    after = prefix + p.find("./w:ins/w:r/w:t", ns).text
    note_ref = p.find("./w:r/w:footnoteReference", ns).attrib[f"{{{W}}}id"]
    linked = notes.find(f'./w:footnote[@w:id="{note_ref}"]/w:p/w:r/w:t', ns).text
    assert (before, after, linked) == ("Il termine è di trenta giorni", "Il termine è di quindici giorni", "quindici giorni")
    assert rels[0].attrib == {"Id": "rId1", "Type": f"{REL}/footnotes", "Target": "footnotes.xml"}
    assert archive.read("word/document.xml") != archive.read("word/footnotes.xml")
print(f"ZIP SHA-256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"Corpo prima: {before}\nCorpo dopo: {after}\nNota 1: {linked}")
print("Oracolo OOXML passato; nessun reader Rust invocato.")
