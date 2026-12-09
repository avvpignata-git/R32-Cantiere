"""Experimental exact decision identity for two R33-owned synthetic lists."""
from collections import Counter


def carry_decisions(left_ids, right_ids):
    left, right = Counter(left_ids), Counter(right_ids)
    exact = sorted(k for k in left.keys() & right.keys() if left[k] == right[k] == 1)
    ambiguous = sorted(k for k in left.keys() | right.keys() if max(left[k], right[k]) > 1)
    missing = sorted(k for k in left.keys() - right.keys() if left[k] == 1)
    return {"exact": exact, "ambiguous": ambiguous, "missing": missing}
