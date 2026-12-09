from email.message import EmailMessage
from email.parser import BytesParser
from email.policy import SMTP, default
from pathlib import Path
import sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

def attachment(m, name, data):
    m.add_attachment(data, maintype="application", subtype="octet-stream", filename=name)

def make(name, fn):
    m = EmailMessage(policy=SMTP)
    m["From"] = "synthetic@example.invalid"
    m.set_content("Testo sintetico.")
    fn(m)
    for i, p in enumerate(x for x in m.walk() if x.is_multipart()):
        p.set_boundary(f"r33-fixture-{i}")
    raw = m.as_bytes()
    (out / f"{name}.eml").write_bytes(raw)
    parsed = BytesParser(policy=default).parsebytes(raw)
    rows = []
    for p in parsed.walk():
        if p.is_multipart():
            continue
        fname = p.get_filename()
        if p.get_content_disposition() != "attachment" and not fname:
            continue
        data = p.get_payload(decode=True)
        assert not p.defects and data is not None
        rows.append((len(rows) + 1, fname.encode().hex() if fname else "-",
                     p.get_content_type() if p["Content-Type"] else "-", len(data), data.hex()))
    (out / f"{name}.oracle.tsv").write_text("".join("\t".join(map(str, r)) + "\n" for r in rows))
    return raw

def names(m):
    for name, data in [("prova.bin", b"\0\xff"), ("prova.bin", b"\1"), ("../perizia-é-🧪.bin", b"\0\xc3\xa9")]:
        attachment(m, name, data)

def nested(m):
    inner = EmailMessage(policy=SMTP)
    inner.set_content("Interno.")
    attachment(inner, "dentro.bin", b"\x00\x80")
    m.make_mixed()
    m.attach(inner)

raw = make("names", names)
nest = make("nested", nested)
make("nameless", lambda m: attachment(m, None, b"\x01\x02"))
head = b"Content-Disposition: attachment\r\n"
defects = {
    "missing-close": raw.replace(b"--r33-fixture-0--\r\n", b""),
    "nested-cut": nest.replace(b"--r33-fixture-1--\r\n", b""),
    "missing-separator": head + b"bad\r\n",
    "ambiguous": head + b"Content-Type: text/plain\r\nContent-Type: image/png\r\n\r\nabc",
    "malformed-b64": head + b"Content-Transfer-Encoding: base64\r\n\r\nY!Q==",
    "qp-deferred": head + b"Content-Transfer-Encoding: quoted-printable\r\n\r\n=E9",
    "message-deferred": head + b"Content-Type: message/rfc822\r\n\r\nFrom: synthetic@example.invalid\r\n\r\nbody",
}
for name, data in defects.items():
    (out / f"{name}.eml").write_bytes(data)
for name in ("missing-close", "nested-cut"):
    scanned = BytesParser(policy=default).parsebytes(defects[name])
    assert any(type(d).__name__ == "CloseBoundaryNotFoundDefect" for p in scanned.walk() for d in p.defects)
print("Python email oracle: 3 positive fixtures; nested and top-level missing end markers independently detected")
