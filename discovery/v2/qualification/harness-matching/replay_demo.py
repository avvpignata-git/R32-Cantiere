"""Acceptance probe for the exact local R33 work view; never writes state."""
import json
from hashlib import sha256

from context_budget import LAYERS, encoded, ref


def local_view(packet, state):
    """Build from the current local selection and its derived context only."""
    if (type(packet) is not dict or set(packet) != {"project", "layers", "optional_abstracts"}
            or packet["project"] != state.project
            or type(packet["layers"]) is not list
            or tuple(row.get("layer") for row in packet["layers"] if type(row) is dict) != LAYERS
            or len(packet["layers"]) != len(LAYERS)
            or type(state.selection_version) is not int or state.selection_version < 0
            or type(state.approved_decisions) is not tuple
            or not 1 <= len(state.approved_decisions) <= 16):
        raise ValueError("invalid local view")
    for identity in (state.project, state.root, state.active, state.procedure_revision,
                     *state.approved_decisions):
        ref(identity)
    if len(set(state.approved_decisions)) != len(state.approved_decisions):
        raise ValueError("ambiguous local decisions")
    # Hash the complete local view, not just the provider-facing packet. The
    # local selection version distinguishes A -> B -> A.
    binding = {
        "schema": "r33-t16-view-1",
        "scope": [state.project, state.root, state.active, state.selection_version],
        "procedure_revision": state.procedure_revision,
        "decisions": list(state.approved_decisions),
        "packet": packet,
    }
    return sha256(encoded(binding)).hexdigest()


def assess_receipt(packet, state, receipt):
    """Acknowledgement for this exact view, not permission or a state update."""
    try:
        current = local_view(packet, state)
    except (ValueError, TypeError, RecursionError):
        return "local_view_unavailable"
    if (type(receipt) is not dict
            or set(receipt) != {"view_sha256", "acknowledged_decision_ids"}
            or type(receipt["view_sha256"]) is not str):
        return "invalid_receipt"
    if receipt["view_sha256"] != current:
        return "stale_or_different_view"
    claimed = receipt["acknowledged_decision_ids"]
    if (type(claimed) is not list or len(claimed) != len(state.approved_decisions)
            or not all(type(item) is str for item in claimed)
            or set(claimed) != set(state.approved_decisions)):
        return "different_decisions"
    return "acknowledged"


def simulated_roundtrip(packet, state, transport):
    """Small fixtures in different layouts, not implementations of providers."""
    receipt = {"view_sha256": local_view(packet, state),
               "acknowledged_decision_ids": list(state.approved_decisions)}
    if transport == "alpha":
        return json.loads(encoded({"receipt": receipt}))["receipt"]
    if transport == "beta":
        return json.loads(encoded(["context", receipt]))[1]
    raise ValueError("unknown simulation")
