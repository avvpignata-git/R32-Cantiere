"""Initial lab bridge: read one fixed member of an in-memory synthetic ZIP."""
from io import BytesIO
from zipfile import BadZipFile, ZipFile

_PART = "word/document.xml"
_MAX_PACKAGE = 65536
_MAX_PART = 16384


def main_part(package):
    if type(package) is not bytes or not 1 <= len(package) <= _MAX_PACKAGE:
        raise ValueError("invalid package size")
    try:
        with ZipFile(BytesIO(package)) as archive:
            members = [member for member in archive.infolist() if member.filename == _PART]
            if len(members) != 1 or not 1 <= members[0].file_size <= _MAX_PART:
                raise ValueError("missing, ambiguous or oversized main part")
            with archive.open(members[0]) as source:
                part = source.read(_MAX_PART + 1)
    except (BadZipFile, RuntimeError, NotImplementedError):
        raise ValueError("invalid package") from None
    if not 1 <= len(part) <= _MAX_PART:
        raise ValueError("invalid part size")
    return part
