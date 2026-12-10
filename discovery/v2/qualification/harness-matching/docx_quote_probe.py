"""Read-only text views of one synthetic WordprocessingML paragraph."""
import xml.etree.ElementTree as ET

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
_MAX_XML = 8192
_REV_ATTRS = {_W + name for name in ("id", "author", "date")}


def _structural(node):
    if (node.text or "").strip(" \t\r\n") or (node.tail or "").strip(" \t\r\n"):
        raise ValueError("unexpected mixed paragraph content")


def _run(node, expected):
    if node.tag != _W + "r" or node.attrib or not len(node):
        raise ValueError("unsupported run structure")
    _structural(node)
    chunks = []
    for part in node:
        if (part.tag != expected or len(part) or set(part.attrib) - {_SPACE}
                or (part.tail or "").strip(" \t\r\n")):
            raise ValueError("unsupported run content")
        text = part.text or ""
        if any(c in text for c in "\t\r\n"):
            raise ValueError("unsupported embedded whitespace")
        space = part.get(_SPACE)
        if space not in (None, "preserve", "default"):
            raise ValueError("invalid space declaration")
        if text != text.strip(" ") and space != "preserve":
            raise ValueError("ambiguous boundary space")
        chunks.append(text)
    return "".join(chunks)


def paragraph_text(xml, *, view):
    """Project before/after simple tracked runs; refuse unsupported structures."""
    if type(view) is not str or view not in ("before", "after"):
        raise ValueError("explicit view required")
    if type(xml) is not bytes or not 1 <= len(xml) <= _MAX_XML or b"<!" in xml or b"<?" in xml:
        raise ValueError("invalid paragraph")
    try:
        # Passing str fixes UTF-8 for this fixture interface, irrespective of platform.
        paragraph = ET.fromstring(xml.decode("utf-8"))
    except (UnicodeError, ET.ParseError):
        raise ValueError("invalid paragraph") from None
    if paragraph.tag != _W + "p" or paragraph.attrib or not 1 <= len(paragraph) <= 128:
        raise ValueError("expected one simple paragraph")
    _structural(paragraph)
    chunks = []
    for node in paragraph:
        if node.tag == _W + "r":
            chunks.append(_run(node, _W + "t"))
            continue
        if node.tag not in (_W + "ins", _W + "del"):
            raise ValueError("unsupported paragraph structure")
        if set(node.attrib) - _REV_ATTRS or not len(node):
            raise ValueError("unsupported revision metadata or body")
        _structural(node)
        inserted = node.tag == _W + "ins"
        # Validate even the branch excluded from the selected view.
        text = "".join(_run(child, _W + ("t" if inserted else "delText")) for child in node)
        if (view == "after") == inserted:
            chunks.append(text)
    return "".join(chunks)
