"""Independent parser; fixed synthetic inputs only."""
from pathlib import Path
import xml.etree.ElementTree as ET

expected = [
    ("È <qui> & là.\r\nRiga 2.", '  voce\t"citata"\nterza\rfine  '),
    ("É|E\u0301|🙂", "e\u0301|é|🙂"),
    ('&amp; &#13; &quot; ]]> "testo"', "&amp; &#9; <fonte> 'nota'"),
    ("", ""),
    ("Testo ordinario.", "fonte 1"),
    ("é\t\n\r", "é\t\n\r"),
]
root = ET.fromstring(Path("fixture.xml").read_bytes())
assert root.tag == "prove" and not root.attrib and root.text is None
actual = []
for elem in root:
    assert elem.tag == "citazione" and not len(elem) and elem.tail is None
    assert set(elem.attrib) == {"etichetta"}
    actual.append(((elem.text or "").encode("utf-8"), elem.attrib["etichetta"].encode("utf-8")))
assert actual == [(t.encode("utf-8"), a.encode("utf-8")) for t, a in expected]
print("Oracolo indipendente: 6 coppie, 12 campi UTF-8 identici.")
