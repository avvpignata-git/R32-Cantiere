"""Generate offline Rust range tests from hash-matched Python anchor fixtures."""
import hashlib
import json
from pathlib import Path
import sys

from source_anchor import exact_passage


def quoted(value):
    return json.dumps(str(value), ensure_ascii=False)


def fixtures():
    return {
        "empty": b"",
        "ascii": b"testo di prova",
        "mixed": "È 🧭 e\u0301 漢\n".encode(),
        "control": b"a\r\nb\x00c",
        "bom": "\ufeffTesto".encode(),
        "bad_tail": b"testo\xff",
        "bad_head": b"\xc0\xafgood",
        "surrogate": b"x\xed\xa0\x80y",
        "truncated": b"x\xf0\x9f\x87",
        "max_slice": b"x" * 4096,
        "oversize_slice": b"x" * 4097,
        "max_snapshot": b"x" * 65536,
        "oversize_snapshot": b"x" * 65537,
    }


def probes(source):
    size = len(source)
    offsets = sorted(set(range(min(9, size + 1))) | {size, size + 1})
    pairs = {(start, end) for start in offsets for end in offsets}
    pairs.update({(0, 4095), (0, 4096), (0, 4097), (size - min(4096, size), size),
                  (size - min(4097, size), size), (size, 0), (size, (1 << 64) - 1)})
    return sorted(pairs)


def as_expected(source, digest, start, end):
    try:
        phrase = exact_passage(source, digest, start, end)
    except ValueError:
        return "None"
    return "Some(&[" + ",".join(str(byte) for byte in phrase.encode()) + "][..])"


def generate(destination):
    directory = destination.parent
    source_path = Path(__file__).with_name("source_slice.rs").resolve()
    body = [f"#[path={quoted(source_path)}] mod source_slice;"]
    total, valid = 0, 0
    for name, source in fixtures().items():
        fixture = directory / (name + ".bin")
        fixture.write_bytes(source)
        bindings = f"    let source = include_bytes!({quoted(fixture.resolve())});"
        body.extend([f"#[test] fn differential_{name}() {{", bindings])
        digest = hashlib.sha256(source).hexdigest()
        for start, end in probes(source):
            expected = as_expected(source, digest, start, end)
            rust_end = "usize::MAX" if end == (1 << 64) - 1 else str(end)
            body.append(f"    assert_eq!(source_slice::checked_passage(source, {start}, "
                        f"{rust_end}).map(str::as_bytes), {expected}, \"{name}:{start}:{end}\");")
            total += 1
            valid += expected != "None"
        body.append("}")
    destination.write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"{total} shared range probes: {valid} accepted, {total - valid} refused")


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
