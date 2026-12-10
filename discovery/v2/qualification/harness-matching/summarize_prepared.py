"""Summarize paired batch times in the independent runs' original CSVs."""
from collections import defaultdict
import csv
from pathlib import Path
from statistics import median
import sys

print("run,bytes,quotes,pairs,each_median_ns,once_median_ns,paired_speedup_median")
for file in sys.argv[1:]:
    rows = defaultdict(list)
    with Path(file).open() as f:
        for x in csv.DictReader(f):
            rows[int(x["bytes"]), int(x["quotes"])].append((float(x["each_ns"]), float(x["once_ns"])))
    for (size, count), samples in sorted(rows.items()):
        each = median(a for a, _ in samples)
        once = median(b for _, b in samples)
        paired = median(a / b for a, b in samples)
        print(f"{Path(file).stem},{size},{count},{len(samples)},{each:.1f},{once:.1f},{paired:.2f}")
