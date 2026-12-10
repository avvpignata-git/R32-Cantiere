"""Initial source-anchor experiment over synthetic, locally owned document bytes."""
import hashlib


def exact_passage(source_bytes, expected_digest, start, end):
    if (not isinstance(source_bytes, bytes) or len(source_bytes) > 65536
            or type(start) is not int or type(end) is not int
            or not 0 <= start < end <= len(source_bytes)
            or end - start > 4096
            or hashlib.sha256(source_bytes).hexdigest() != expected_digest):
        raise ValueError("anchor not valid for this source version")
    return source_bytes[start:end].decode("utf-8")
