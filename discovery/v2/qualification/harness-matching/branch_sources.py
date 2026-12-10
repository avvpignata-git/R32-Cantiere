"""Locally scoped draft-source projection and read-only citation resolution."""
from context_budget import LAYERS, ref, select_context
from source_anchor import resolve
from work_branch import lineage


def linked_ids(state, records, associations):
    history = lineage(state.project, records, state.active)
    if history[0][0] != state.root:
        raise ValueError("draft does not belong to this work tree")
    ids = set()
    for draft_id, _ in history:
        links = associations.get((state.project, draft_id), ())
        if type(links) is not tuple or len(links) > 32:
            raise ValueError("invalid local source associations")
        ids.update(ref(link) for link in links)
        if len(ids) > 32:
            raise ValueError("too many sources in active draft lineage")
    return ids


def read_for_active_draft(state, records, associations, allowed, snapshots, request_id):
    """No adapter can assign an ID to a branch or supply a snapshot."""
    if ref(request_id) not in linked_ids(state, records, associations):
        raise ValueError("anchor not linked to active draft lineage")
    return resolve(state.project, allowed, snapshots, request_id)


def context_for_draft(state, records, associations, allowed, snapshots, descriptions,
                      required, budget):
    """Project approved, current source abstracts; do not emit excluded IDs."""
    ids = linked_ids(state, records, associations)
    if type(required) is not dict or set(required) != set(LAYERS) - {"evidence_refs"}:
        raise ValueError("expected six local layers; source layer is derived")
    items, unavailable = [], 0
    for anchor_id in sorted(ids):
        row = descriptions.get((state.project, anchor_id))
        if (type(row) is not dict or row.get("approved") is not True
                or row.get("project") != state.project or row.get("id") != anchor_id):
            unavailable += 1
            continue
        try:
            resolve(state.project, allowed, snapshots, anchor_id)
        except ValueError:
            unavailable += 1
            continue
        items.append(row)
    six_plus_sources = {**required, "evidence_refs": {
        "scope": state.project, "revision": f"draft-{state.selection_version}",
        "text": "Usare solo le fonti della bozza attiva elencate fra i materiali facoltativi.",
    }}
    packet, audit = select_context(state.project, six_plus_sources, items, budget)
    return packet, {**audit, "unavailable_link_count": unavailable}
