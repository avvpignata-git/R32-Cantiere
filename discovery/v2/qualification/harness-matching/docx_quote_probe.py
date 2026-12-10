"""Initial lab bridge for one plain synthetic OOXML paragraph (not a DOCX parser)."""
import xml.etree.ElementTree as ET

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def paragraph_text(xml):
    if type(xml) is not bytes or not 1 <= len(xml) <= 8192 or b"<!" in xml:
        raise ValueError("invalid paragraph")
    try:
        paragraph = ET.fromstring(xml.decode("utf-8"))
    except (UnicodeError, ET.ParseError):
        raise ValueError("invalid paragraph") from None
    if paragraph.tag != _W + "p":
        raise ValueError("expected one paragraph")
    runs = []
    for run in paragraph:
        if run.tag != _W + "r" or len(run) != 1 or run[0].tag != _W + "t" or len(run[0]):
            raise ValueError("unsupported paragraph structure")
        runs.append(run[0].text or "")
    return "".join(runs)
