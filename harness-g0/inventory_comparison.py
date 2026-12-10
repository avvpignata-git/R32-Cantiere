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
            versions[name]
            if version is not None and version.strip():
                versions[name].add(version.strip())
        return {name: tuple(sorted(values)) for name, values in versions.items()}

    before, after = index(left[1]), index(right[1])
    changes = [
        (name, before.get(name), after.get(name))
        for name in sorted(before.keys() | after.keys())
        if before.get(name) != after.get(name)
    ]
    return {
        "sources": (left[0], right[0]),
        "changes": changes[:limit],
        "total": len(changes),
        "truncated": len(changes) > limit,
    }
