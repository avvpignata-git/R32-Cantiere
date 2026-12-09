"""Generate bounded synthetic samples and compare signatures with independent readers."""
import argparse
import io
import json
from pathlib import Path
import random
import sqlite3
import struct
import subprocess
import xml.etree.ElementTree as ET
import zipfile
import zlib

CT = "http://schemas.openxmlformats.org/package/2006/content-types"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
OREL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WORD = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
MAIN = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"

def pdf():
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R >>",
        b"<< /Length 0 >>\nstream\n\nendstream",
    ]
    doc = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, body in enumerate(objects, 1):
        offsets.append(len(doc))
        doc.extend(f"{i} 0 obj\n".encode() + body + b"\nendobj\n")
    start = len(doc)
    doc.extend(b"xref\n0 5\n0000000000 65535 f \n")
    for x in offsets:
        doc.extend(f"{x:010} 00000 n \n".encode())
    doc.extend(f"trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode())
    return bytes(doc)

def png():
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"\x00\x01\x02\x03")) + chunk(b"IEND", b""))

def archive(mode):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        neutral = zipfile.ZipInfo("neutral.txt")
        if mode in {"late-marker", "docx"}:
            neutral.extra = struct.pack("<HH", 0x1234, 4200) + b"x" * 4200
        z.writestr(neutral, b"synthetic")
        if mode == "late-marker":
            z.writestr(zipfile.ZipInfo("[Content_Types].xml"), b"<Types/>")
        if mode == "docx":
            z.writestr(zipfile.ZipInfo("[Content_Types].xml"), (
                f'<Types xmlns="{CT}"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                f'<Default Extension="txt" ContentType="text/plain"/><Override PartName="/word/document.xml" ContentType="{MAIN}"/></Types>'))
            z.writestr(zipfile.ZipInfo("_rels/.rels"), (
                f'<Relationships xmlns="{REL}"><Relationship Id="rId1" Type="{OREL}/officeDocument" Target="word/document.xml"/></Relationships>'))
            z.writestr(zipfile.ZipInfo("word/document.xml"), f'<w:document xmlns:w="{WORD}"><w:body><w:p><w:r><w:t>R33</w:t></w:r></w:p></w:body></w:document>')
    return buf.getvalue()

def materialize(root):
    root.mkdir(exist_ok=True, parents=True)
    pack = archive("zip")
    late = archive("late-marker")
    doc = archive("docx")
    assert all(blob.index(b"[Content_Types].xml") > 4096 for blob in (late, doc))
    cases = {
        "valid.pdf": pdf(), "prefix.pdf": b"%PDF-",
        "valid.png": png(), "prefix.png": png()[:8],
        "generic.zip": pack, "truncated.zip": pack[:38],
        "late-marker.zip": late, "valid.docx": doc, "truncated.docx": doc[:-22],
        "noise.bin": random.Random(33).randbytes(91), "empty.bin": b"",
    }
    for name, data in cases.items():
        (root / name).write_bytes(data)
    db = root / "valid.sqlite"
    db.unlink(missing_ok=True)
    with sqlite3.connect(db) as con:
        con.execute("PRAGMA page_size=512")
        con.execute("CREATE TABLE sample (n INTEGER NOT NULL)")
        con.execute("INSERT INTO sample VALUES (33)")
    (root / "prefix.sqlite").write_bytes(db.read_bytes()[:16])

def docx_fixture(z):
    # Positive oracle for the known fixture profile, never a validator for arbitrary OOXML.
    wanted = {"[Content_Types].xml", "_rels/.rels", "word/document.xml"}
    if not wanted <= set(z.namelist()):
        return False
    types, rels, doc = (ET.fromstring(z.read(k)) for k in ("[Content_Types].xml", "_rels/.rels", "word/document.xml"))
    if (types.tag, rels.tag, doc.tag) != (f"{{{CT}}}Types", f"{{{REL}}}Relationships", f"{{{WORD}}}document"):
        return False
    return (any(x.get("PartName") == "/word/document.xml" and x.get("ContentType") == MAIN for x in types)
            and any(x.get("Type") == f"{OREL}/officeDocument" and x.get("Target") == "word/document.xml" for x in rels)
            and doc.findtext(f".//{{{WORD}}}t") == "R33")

def observe(root, sniff):
    from PIL import Image
    def readable(path, kind):
        if kind == "pdf":
            p = subprocess.run(["pdfinfo", str(path)], stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=5)
            return p.returncode == 0 and b"Pages:" in p.stdout
        if kind == "png":
            with Image.open(path, formats=("PNG",)) as image:
                image.load()
                return image.size == (1, 1) and image.getpixel((0, 0)) == (1, 2, 3)
        if kind == "sqlite":
            with sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True) as db:
                return db.execute("PRAGMA quick_check").fetchall() == [("ok",)] and db.execute("SELECT n FROM sample").fetchall() == [(33,)]
        if kind in {"zip", "docx"}:
            with zipfile.ZipFile(path) as z:
                return z.testzip() is None and (kind == "zip" or docx_fixture(z))
        return False

    expectations = {
        "valid.pdf": ("Pdf", "pdf", True), "prefix.pdf": ("Pdf", "pdf", False),
        "valid.png": ("Png", "png", True), "prefix.png": ("Png", "png", False),
        "valid.sqlite": ("Sqlite", "sqlite", True), "prefix.sqlite": ("Sqlite", "sqlite", False),
        "generic.zip": ("Zip", "zip", True), "truncated.zip": ("Zip", "zip", False),
        "late-marker.zip": ("Zip", "docx", False), "valid.docx": ("Zip", "docx", True),
        "truncated.docx": ("Zip", "docx", False), "noise.bin": ("None", "none", False),
        "empty.bin": ("None", "none", False),
    }
    result = []
    for name, (hint_expected, reader, read_expected) in expectations.items():
        path = root / name
        hint, inspected = subprocess.check_output([sniff, str(path)], text=True, timeout=5).strip().split("\t")
        try:
            ok = readable(path, reader)
        except (OSError, sqlite3.DatabaseError, zipfile.BadZipFile, ET.ParseError):
            ok = False
        assert (hint, ok) == (hint_expected, read_expected), (name, hint, ok)
        assert int(inspected) == min(path.stat().st_size, 4096)
        result.append(dict(fixture=name, hint=hint, inspected_bytes=int(inspected), oracle=reader, oracle_readable=ok))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("dir", type=Path)
    p.add_argument("binary", nargs="?")
    args = p.parse_args()
    materialize(args.dir)
    if args.binary:
        observe(args.dir, args.binary)
