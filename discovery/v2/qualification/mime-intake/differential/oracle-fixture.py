from email.message import EmailMessage
from email.parser import BytesParser
from email.policy import SMTP, default
from hashlib import sha256
import json
from pathlib import Path

message = EmailMessage(policy=SMTP)
message.set_content("Testo sintetico, non allegato.")
for name, data in [("prova.bin", b"\x00\xff"), ("prova.bin", b"\x01"), ("../perizia-é-🧪.bin", b"\x00\xc3\xa9")]:
    message.add_attachment(data, maintype="application", subtype="octet-stream", filename=name)
raw = message.as_bytes()
Path("synthetic-names.eml").write_bytes(raw)
parsed = BytesParser(policy=default).parsebytes(raw)
result = []
for ordinal, part in enumerate(parsed.iter_attachments(), 1):
    decoded = part.get_payload(decode=True)
    result.append(dict(ordinal=ordinal, name=part.get_filename(),
                       decoded_size=len(decoded), sha256=sha256(decoded).hexdigest()))
assert [x["name"] for x in result] == ["prova.bin", "prova.bin", "../perizia-é-🧪.bin"]
Path("synthetic-names.oracle.json").write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
print(f"Verified Python email oracle: {len(result)} synthetic attachments")
