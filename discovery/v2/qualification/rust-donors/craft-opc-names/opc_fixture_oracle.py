"""Generate small ZIP fixtures independently; inspect only directory and relationships."""
from io import BytesIO
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import zipfile

NS = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPES = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
REL = "word/_rels/document.xml.rels"

def run(rels, parts):
    root = ET.Element(f"{{{NS}}}Relationships")
    for idx, (kind, mode, target) in enumerate(rels, 1):
        attrib = {"Id": f"rId{idx}", "Type": TYPES + kind, "Target": target}
        if mode:
            attrib["TargetMode"] = mode
        ET.SubElement(root, f"{{{NS}}}Relationship", attrib)
    data = BytesIO()
    with zipfile.ZipFile(data, "w") as archive:
        archive.writestr(REL, ET.tostring(root, encoding="utf-8"))
        archive.writestr("word/document.xml", b"fixture body (not read)")
        for part in parts:
            archive.writestr(part, b"fixture component (not read)")
    with zipfile.ZipFile(data) as archive:
        names = archive.namelist()
        parsed = ET.fromstring(archive.read(REL))
    rows = [f"P\t{name}" for name in names]
    for node in parsed:
        kind = node.attrib["Type"].removeprefix(TYPES)
        rows.append("\t".join(("D", kind, node.attrib.get("TargetMode", "Internal"), node.attrib["Target"])))
    return subprocess.check_output(
        [str(Path("opc-inventory").resolve())], input="\n".join(rows), text=True
    ).strip()

note = ("footnotes", None, "footnotes.xml")
styles = ("styles", None, "styles.xml")
cases = [
    ("declared and present", [note, styles], ["word/footnotes.xml"], "present\tword/footnotes.xml"),
    ("declared, missing", [note, styles], ["word/styles.xml"], "missing-part"),
    ("present, undeclared", [styles], ["word/footnotes.xml"], "no-declaration"),
    ("declared external", [("footnotes", "External", "https://example.invalid/footnotes.xml")],
     ["word/footnotes.xml"], "not-internal"),
    ("two declarations", [note, ("footnotes", None, "footnotes2.xml")],
     ["word/footnotes.xml"], "ambiguous-declaration"),
    ("two entries for one lookup key", [note],
     ["word/footnotes.xml", "word/Footnotes.xml"], "ambiguous-part"),
]
for label, rels, parts, expected in cases:
    result = run(rels, parts)
    assert result == expected, (label, result, expected)
    print(f"{label}: {result}")
