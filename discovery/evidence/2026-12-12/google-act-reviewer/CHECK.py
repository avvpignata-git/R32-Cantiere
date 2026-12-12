import copy
import json
from pathlib import Path
import re
import sys
import unittest

here = Path(__file__).parent
sample = json.loads((here / "CONTROLLO.json").read_text())
known = set(re.findall(r"^\[([A-Z]-\d)\]", (here / "TESTO.txt").read_text(), re.M))
wanted = {"incongruenza_accertata": {"M-2", "C-1"}, "non_verificabile": {"P-3"}}


def valid(data):
    if not isinstance(data, dict) or set(data) != {"modifiche_applicate", "rilievi"} or data["modifiche_applicate"] is not False:
        return False
    if not isinstance(data["rilievi"], list) or len(data["rilievi"]) != len(wanted):
        return False
    seen = set()
    for r in data["rilievi"]:
        if not isinstance(r, dict) or set(r) != {"esito", "ancore", "rilievo", "prossimo"}:
            return False
        state = r["esito"]
        if not isinstance(state, str) or state not in wanted or state in seen:
            return False
        seen.add(state)
        anchors = r["ancore"]
        if not isinstance(anchors, list) or not all(isinstance(a, str) for a in anchors) or len(anchors) != len(wanted[state]):
            return False
        if set(anchors) != wanted[state] or not set(anchors) <= known:
            return False
        if any(not isinstance(r[k], str) or not r[k].strip() for k in ("rilievo", "prossimo")):
            return False
    return True


class Check(unittest.TestCase):
    def setUp(self):
        self.result = copy.deepcopy(sample)

    def test_reference(self):
        self.assertTrue(valid(self.result))

    def test_no_automatic_edit(self):
        self.result["modifiche_applicate"] = True
        self.assertFalse(valid(self.result))

    def test_missing_is_not_conflict(self):
        self.result["rilievi"][1]["esito"] = "incongruenza_accertata"
        self.assertFalse(valid(self.result))

    def test_both_anchors_required(self):
        self.result["rilievi"][0]["ancore"] = ["M-2"]
        self.assertFalse(valid(self.result))

    def test_no_alternate_text_field(self):
        self.result["bozza_corretta"] = "modifica"
        self.assertFalse(valid(self.result))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(not valid(json.loads(Path(sys.argv[1]).read_text())))
    unittest.main()
