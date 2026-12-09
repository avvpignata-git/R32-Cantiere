"""Offline R33 project-resume acceptance probe; adapters never contact a model."""
import argparse
import hashlib
import json
from pathlib import Path
import re

CAP = 16_384
TOKEN = re.compile(r"[a-z0-9][a-z0-9_.-]{0,63}\Z")
ADAPTERS = ("alpha", "beta")


def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate key")
        out[key] = value
    return out


def load(path):
    with path.open("rb") as f:
        data = f.read(CAP + 1)
    if len(data) > CAP:
        raise ValueError("project exceeds byte limit")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique)


def fields(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise ValueError("unexpected record shape")


def token(value):
    if not isinstance(value, str) or not TOKEN.fullmatch(value):
        raise ValueError("invalid reference")
    return value


def short(value):
    if not isinstance(value, str) or not 1 <= len(value.encode("utf-8")) <= 500:
        raise ValueError("invalid text")
    return value


def project_context(state, requested_project):
    fields(state, "project procedure decisions memory next_action previous_adapter")
    project = token(state["project"])
    if project != token(requested_project):
        raise ValueError("context belongs to a different project")
    p = state["procedure"]
    fields(p, "id revision")
    d = state["decisions"]
    if not isinstance(d, list) or not 1 <= len(d) <= 16:
        raise ValueError("invalid decision list")
    decisions = []
    ids = set()
    for entry in d:
        fields(entry, "id text")
        name = token(entry["id"])
        if name in ids:
            raise ValueError("duplicate decision")
        ids.add(name)
        decisions.append({"id": name, "text": short(entry["text"])})
    mem = state["memory"]
    if not isinstance(mem, list) or len(mem) > 16:
        raise ValueError("invalid memory list")
    refs = []
    for row in mem:
        fields(row, "id project approved")
        if type(row["approved"]) is not bool:
            raise ValueError("invalid approval marker")
        rid, owner = token(row["id"]), token(row["project"])
        if owner == project and row["approved"]:
            refs.append(rid)
    if len(set(refs)) != len(refs):
        raise ValueError("duplicate memory reference")
    previous = state["previous_adapter"]
    fields(previous, "id private_session")
    if previous["id"] not in ADAPTERS:
        raise ValueError("invalid prior adapter")
    short(previous["private_session"])  # Intentionally excluded from packet and receipt.
    return {"project": project, "procedure": {"id": token(p["id"]), "revision": token(p["revision"])},
            "decisions": decisions, "memory_refs": sorted(refs), "next_action": token(state["next_action"])}


def simulate(context, target):
    if target not in ADAPTERS:
        raise ValueError("unknown fixture adapter")
    # Two incompatible fictitious transport shapes, both measured against local context.
    wire = ({"context": context} if target == "alpha"
            else {"input": [{"kind": "r33_project", "data": context}]})
    received = wire["context"] if target == "alpha" else wire["input"][0]["data"]
    raw = json.dumps(received, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()
    return {"adapter": target, "received": received, "context_sha256": hashlib.sha256(raw).hexdigest(),
            "provider_called": False, "tools_run": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--project", required=True)
    parser.add_argument("--adapter", required=True, choices=ADAPTERS)
    args = parser.parse_args()
    try:
        print(json.dumps(simulate(project_context(load(args.fixture), args.project), args.adapter), indent=2))
    except (OSError, ValueError, RecursionError):
        parser.exit(2, "Project fixture rejected; no adapter invoked.\n")


if __name__ == "__main__":
    main()
