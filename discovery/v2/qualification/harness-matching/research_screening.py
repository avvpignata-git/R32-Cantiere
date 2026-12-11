"""Initial read-only gate: hits without a local classification stay pending."""
from context_budget import ref
from research_brief import Finding


def screen_hits(hit_ids, local_choices):
    """Prototype for a trusted local reviewer; no retrieval scores used as stance."""
    if type(hit_ids) is not tuple or len(hit_ids) > 32 or type(local_choices) is not dict:
        raise ValueError("invalid review batch")
    hits = tuple(ref(item) for item in hit_ids)
    if len(set(hits)) != len(hits) or set(local_choices) - set(hits):
        raise ValueError("choices outside the current hit set")
    if any(type(x) is not str or x not in ("a-favore", "contrari", "non-pertinente")
           for x in local_choices.values()):
        raise ValueError("invalid local classification")
    if set(hits) - set(local_choices):
        return None, "candidati-da-esaminare"
    return tuple(Finding(hit, local_choices[hit]) for hit in hits
                 if local_choices[hit] != "non-pertinente"), "riscontri-classificati"
