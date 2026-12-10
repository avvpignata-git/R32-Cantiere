"""Initial replay of an R33 context through two simulated wire formats."""
import json
from hashlib import sha256

from context_budget import encoded
from identity_boundary import carry_decisions


def simulated_roundtrip(packet, state, transport):
    if packet is None or packet.get("project") != state.project:
        raise ValueError("no local packet for project")
    # These are deterministic local test codecs, not provider integrations.
    if transport == "alpha":
        received = json.loads(encoded({"project_packet": packet}))["project_packet"]
    elif transport == "beta":
        received = json.loads(encoded(["context", packet]))[1]
    else:
        raise ValueError("unknown simulation")
    ids = list(state.approved_decisions)
    acknowledgements = carry_decisions(ids, ids)
    return {
        "project": received["project"],
        "packet_sha256": sha256(encoded(received)).hexdigest(),
        "procedure_revision": state.procedure_revision,
        "decisions": acknowledgements["exact"],
    }
