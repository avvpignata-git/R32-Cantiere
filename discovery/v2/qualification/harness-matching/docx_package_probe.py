"""Small conservative Word package profile for the quotation lab, read only."""
from dataclasses import replace
from io import BytesIO
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZIP_DEFLATED, ZIP_STORED, ZipFile

from citation_wording import QuoteClaim, assess_quote
from docx_quote_probe import _W, paragraph_text

_PART = "word/document.xml"
_TYPES = "[Content_Types].xml"
_RELS = "_rels/.rels"
_REQUIRED = {_PART, _TYPES, _RELS}
_ALLOWED = _REQUIRED | {"word/header1.xml"}
_LIMITS = {_PART: 16384, _TYPES: 4096, _RELS: 4096, "word/header1.xml": 8192}
_MAX_PACKAGE = 65536
_CONTENT_NS = "{http://schemas.openxmlformats.org/package/2006/content-types}"
_REL_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"
_REL_TYPE = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
_DOC_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"


def _xml(raw):
    # This lab uses UTF-8 snippets without DOCTYPE, comments or declarations.
    if b"<!" in raw or b"<?" in raw:
        raise ValueError("unsupported XML declaration")
    try:
        return ET.fromstring(raw.decode("utf-8"))
    except (UnicodeError, ET.ParseError):
        raise ValueError("invalid package XML") from None


def _structural(node):
    if (node.text or "").strip(" \t\r\n") or (node.tail or "").strip(" \t\r\n"):
        raise ValueError("unexpected mixed content")


def _manifest(types, rels):
    if types.tag != _CONTENT_NS + "Types" or types.attrib or not 1 <= len(types) <= 8:
        raise ValueError("unsupported content types")
    _structural(types)
    seen = set()
    main_type = None
    for part in types:
        _structural(part)
        if len(part):
            raise ValueError("unsupported type entry")
        if part.tag == _CONTENT_NS + "Override" and set(part.attrib) == {"PartName", "ContentType"}:
            key = part.get("PartName")
            if key not in ("/" + _PART, "/word/header1.xml"):
                raise ValueError("unsupported declared part")
            if key == "/" + _PART:
                main_type = part.get("ContentType")
        elif part.tag == _CONTENT_NS + "Default" and set(part.attrib) == {"Extension", "ContentType"}:
            key = part.get("Extension")
            if key not in ("rels", "xml"):
                raise ValueError("unsupported part extension")
        else:
            raise ValueError("unsupported type entry")
        if key in seen:
            raise ValueError("duplicate type entry")
        seen.add(key)
    if main_type != _DOC_TYPE:
        raise ValueError("wrong main content type")
    if rels.tag != _REL_NS + "Relationships" or rels.attrib or len(rels) != 1:
        raise ValueError("unsupported package relationships")
    entry = rels[0]
    _structural(rels)
    _structural(entry)
    if (entry.tag != _REL_NS + "Relationship" or len(entry)
            or set(entry.attrib) != {"Id", "Type", "Target"} or not entry.get("Id")
            or entry.get("Type") != _REL_TYPE or entry.get("Target") != _PART):
        raise ValueError("unsupported main relationship")


def main_part(package):
    """Validate a limited manifest and read only three fixed member names."""
    if type(package) is not bytes or not package.startswith(b"PK\x03\x04") or len(package) > _MAX_PACKAGE:
        raise ValueError("invalid package framing or size")
    try:
        with ZipFile(BytesIO(package)) as archive:
            members = {}
            for entry in archive.infolist():
                name = entry.filename
                if (name not in _ALLOWED or name in members or entry.orig_filename != name
                        or entry.is_dir() or entry.flag_bits & 1
                        or entry.compress_type not in (ZIP_STORED, ZIP_DEFLATED)
                        or not 1 <= entry.file_size <= _LIMITS[name]):
                    raise ValueError("unsupported archive member")
                members[name] = entry
            if not _REQUIRED <= members.keys():
                raise ValueError("missing required package part")

            def read(name):
                with archive.open(members[name]) as stream:
                    raw = stream.read(_LIMITS[name] + 1)
                if len(raw) != members[name].file_size:
                    raise ValueError("part size mismatch")
                return raw

            _manifest(_xml(read(_TYPES)), _xml(read(_RELS)))
            return read(_PART)
    except (BadZipFile, RuntimeError, NotImplementedError, OSError):
        raise ValueError("unreadable package") from None


def selected_text(package, *, paragraph, view):
    """Resolve a local zero-based index only in a body of direct paragraphs."""
    if type(paragraph) is not int or not 0 <= paragraph < 32:
        raise ValueError("invalid local paragraph index")
    root = _xml(main_part(package))
    if root.tag != _W + "document" or root.attrib or len(root) != 1:
        raise ValueError("unsupported document structure")
    _structural(root)
    body = root[0]
    if body.tag != _W + "body" or body.attrib or not 1 <= len(body) <= 32:
        raise ValueError("unsupported body structure")
    _structural(body)
    if any(item.tag != _W + "p" for item in body) or paragraph >= len(body):
        raise ValueError("paragraph unavailable under this profile")
    for item in body:
        if (item.tail or "").strip(" \t\r\n"):
            raise ValueError("unexpected mixed content")
    return paragraph_text(ET.tostring(body[paragraph], encoding="utf-8"), view=view)


def assess_package(package, *, paragraph, view, state, records, associations, allowed, snapshots, claim):
    """A trusted caller selects the paragraph and the candidate reference."""
    if type(claim) is not QuoteClaim:
        raise ValueError("invalid quote claim")
    words = selected_text(package, paragraph=paragraph, view=view)
    return assess_quote(state, records, associations, allowed, snapshots,
                        replace(claim, proposed=words))
