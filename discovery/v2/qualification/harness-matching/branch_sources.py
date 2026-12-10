"""Initial composition: selected draft lineage limits known source references."""
from source_anchor import resolve
from work_branch import lineage


def read_for_active_draft(state, records, associations, allowed, snapshots, request_id):
    """Associations are local metadata, not content supplied by an adapter."""
    history = lineage(state.project, records, state.active)
    if history[0][0] != state.root:
        raise ValueError("draft does not belong to this work tree")
    if type(request_id) is not str or not 0 < len(request_id) <= 128:
        raise ValueError("invalid anchor ID")
    if not any(request_id in associations.get((state.project, draft_id), ())
               for draft_id, _ in history):
        raise ValueError("anchor not linked to active draft lineage")
    return resolve(state.project, allowed, snapshots, request_id)
