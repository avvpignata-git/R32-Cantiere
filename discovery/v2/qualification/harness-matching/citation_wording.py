"""Initial read-only distinction between a verbatim quotation and other wording."""
from branch_sources import read_for_active_draft
from context_budget import bounded_text, ref


def is_verbatim(state, records, associations, allowed, snapshots, rid, proposed):
    """Match the entire allowed passage exactly; no legal or semantic verdict."""
    if type(proposed) is not str:
        raise ValueError("invalid proposed quotation")
    return read_for_active_draft(
        state, records, associations, allowed, snapshots, ref(rid)
    ) == bounded_text(proposed)
