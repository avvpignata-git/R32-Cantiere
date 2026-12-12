"""Offline R33 prototype for comparing two identified synthetic inventories."""
from collections import defaultdict


def compare(left, right, *, limit):
    """Return a deterministic comparison with both source IDs and full count."""
    if not left or not right or not left[0].strip() or not right[0].strip():
        raise ValueError("Both inventory sources must be identified")
    if limit < 0:
        raise ValueError("The row limit must be nonnegative")

    def index(rows):
        versions = defaultdict(set)
        for name, version in rows:
            observed = versions[name]
            if version is not None and version.strip():
                observed.add(version.strip())
        return {name: tuple(sorted(values)) for name, values in versions.items()}

    before, after = index(left[1]), index(right[1])
    changes = []
    total = 0
    for name in sorted(before.keys() | after.keys()):
        old_versions, new_versions = before.get(name), after.get(name)
        if old_versions != new_versions:
            total += 1
            if len(changes) < limit:
                changes.append((name, old_versions, new_versions))
    return {
        "sources": (left[0], right[0]),
        "changes": changes,
        "total": total,
        "truncated": total > limit,
    }
