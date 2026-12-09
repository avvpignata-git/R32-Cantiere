"""Non-writing acceptance probe: a resumed model may acknowledge, not edit, R33 decisions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from identity_boundary import carry_decisions

MAX_BYTES = 16_384
TOKEN = re.compile(r"[a-z0-9][a-z0-9_.-]{0,63}\Z")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")


def no_duplicate(pairs):
    out = {}
    for key, v in pairs:
        if key in out:
            raise ValueError("duplicate key")
        out[key] = v
    return out


def read(path):
    with path.open("rb") as f:
        raw = f.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("limit")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicate)


def receipt(status):
    return {"resume_status": status, "decision_writes": 0}


def ids(values):
    if (not isinstance(values, list) or not 1 <= len(values) <= 16
            or not all(isinstance(v, str) and TOKEN.fullmatch(v) for v in values)):
        raise ValueError("invalid decisions")
    return values


def evaluate(local, output):
    # local comes from the test harness, never from the provider. A hash binds
    # bytes; it does not authenticate whoever supplied them.
    if (not isinstance(local, dict) or set(local) !=
            {"adapter", "received", "context_sha256", "provider_called", "tools_run"}
            or local["adapter"] not in ("alpha", "beta")
            or local["provider_called"] is not False or local["tools_run"] is not False
            or not isinstance(local["received"], dict)):
        return receipt("local_context_missing")
    context = local["received"]
    if set(context) != {"project", "procedure", "decisions", "memory_refs", "next_action"}:
        return receipt("local_context_missing")
    try:
        project = context["project"]
        if not isinstance(project, str) or not TOKEN.fullmatch(project):
            return receipt("local_context_missing")
        decisions = context["decisions"]
        if (not isinstance(decisions, list) or not all(isinstance(row, dict)
                and set(row) == {"id", "text"} and isinstance(row["text"], str) for row in decisions)):
            return receipt("local_context_missing")
        original = ids([row["id"] for row in decisions])
        normalized = json.dumps(context, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()
        digest = sha256(normalized).hexdigest()
    except (ValueError, KeyError, TypeError, RecursionError):
        return receipt("local_context_missing")
    if len(set(original)) != len(original) or local["context_sha256"] != digest:
        return receipt("local_context_missing")
    if not isinstance(output, dict) or set(output) != {"project", "context_sha256", "acknowledged_decision_ids"}:
        return receipt("invalid_adapter_output")
    if output["project"] != project:
        return receipt("different_project")
    if (not isinstance(output["context_sha256"], str)
            or not DIGEST.fullmatch(output["context_sha256"]) or output["context_sha256"] != digest):
        return receipt("context_changed")
    try:
        incoming = ids(output["acknowledged_decision_ids"])
    except ValueError:
        return receipt("invalid_adapter_output")
    result = carry_decisions(original, incoming)
    if result["ambiguous"]:
        return receipt("ambiguous_decisions")
    if result["missing"] or len(result["exact"]) != len(incoming):
        return receipt("different_decisions")
    return receipt("acknowledged")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trusted_local_fixture", type=Path)
    parser.add_argument("simulated_adapter_output", type=Path)
    a = parser.parse_args()
    try:
        local = read(a.trusted_local_fixture)
    except (OSError, ValueError, RecursionError):
        print(json.dumps(receipt("local_context_missing")))
        raise SystemExit(2)
    try:
        result = evaluate(local, read(a.simulated_adapter_output))
    except (OSError, ValueError, RecursionError):
        result = receipt("invalid_adapter_output")
    print(json.dumps(result))
    if result["resume_status"] != "acknowledged":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
