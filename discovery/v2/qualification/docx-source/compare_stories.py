"""Compare emitted model stories with the independent OOXML fixture oracle."""
import sys
from pathlib import Path

oracle_path, donor_path = map(Path, sys.argv[1:])
labels = {
    "Corpo prima: ": "body/0/before",
    "Corpo dopo: ": "body/0/after",
    "Nota 1: ": "body/0/linked-footnote/0",
}
expected = {}
for row in oracle_path.read_text(encoding="utf-8").splitlines():
    for prefix, story in labels.items():
        if row.startswith(prefix):
            assert story not in expected
            expected[story] = row[len(prefix):]
assert set(expected) == set(labels.values())
got = {}
for row in donor_path.read_text(encoding="utf-8").splitlines():
    if row.startswith("R33_STORY "):
        story, wording = row.removeprefix("R33_STORY ").split("\t", 1)
        assert story not in got
        got[story] = wording
assert got == expected, {"got": got, "expected": expected}
assert len(got) == 3
for story, wording in sorted(got.items()):
    print(f"{story}\t{wording}")
print("3/3 named model stories match the independent OOXML oracle.")
