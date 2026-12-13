#!/usr/bin/env python3
"""Exercise only the pinned upstream quote checker, with invented local texts."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

tool = Path(sys.argv[1]).resolve()
payload = tool.read_bytes()
header = f"blob {len(payload)}\0".encode()
assert hashlib.sha1(header + payload).hexdigest() == "8bf2a4a0dba69a39d641fc1ead4c1f1962ca02fd"
cases = [
    ("pagina esatta", "Page 1\nLa prova resta integra.\n", '"La prova resta integra." (a p1)', 0, "1 quotes checked"),
    ("pagina errata", "Page 1\nLa prova resta integra.\nPage 2\nIl registro è vuoto.\n", '"La prova resta integra." (a p2)', 1, "not found on the cited page"),
    ("testo semplice, posizione non verificata", "La prova resta integra.\n", '"La prova resta integra." (a p42)', 0, "1 quotes checked"),
    ("punteggiatura mutata", "Page 1\nSì, resta agli atti.\n", '"Sì resta agli atti!" (a p1)', 0, "1 quotes checked"),
    ("omissione di negazione inglese", "Page 1\nThe witness did not sign the register.\n", '"The witness did ... sign the register." (a p1)', 1, "drops a negation"),
    ("omissione di negazione italiana", "Page 1\nIl testimone non ha firmato il registro.\n", '"Il testimone ... ha firmato il registro." (a p1)', 0, "1 quotes checked"),
]
for name, raw, note, status, marker in cases:
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        source = root / "sources" / "raw" / "a.txt"
        source.parent.mkdir(parents=True)
        source.write_text(raw, encoding="utf-8")
        (root / "note.md").write_text(note, encoding="utf-8")
        check = subprocess.run([sys.executable, "-IB", str(tool), str(root)], env={"HOME": work, "PATH": "/usr/bin:/bin"}, capture_output=True, text=True, timeout=5)
        assert (check.returncode == status and marker in check.stdout), (name, check.returncode, check.stdout, check.stderr)
        print(f"{name}: esito upstream atteso ({status})")
