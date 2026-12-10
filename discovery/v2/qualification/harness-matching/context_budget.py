"""Measure a synthetic R33 context projection locally; no model or file retrieval."""
import json
import re

LAYERS = ("studio_rules", "specialist_skills", "practice_area_rules", "project_overview",
          "issue", "evidence_refs", "current_task")
REF = re.compile(r"[a-z0-9][a-z0-9_.-]{0,63}\Z")
MAX_BUDGET = 65536


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def ref(v):
    if not isinstance(v, str) or not REF.fullmatch(v):
        raise ValueError("invalid reference")
    return v


def bounded_text(v):
    if not isinstance(v, str) or not 1 <= len(v.encode("utf-8")) <= 4096:
        raise ValueError("invalid content")
    return v


def select_context(project, required, items, budget):
    ref(project)
    if type(budget) is not int or not 1 <= budget <= MAX_BUDGET:
        raise ValueError("invalid byte budget")
    if not isinstance(required, dict) or set(required) != set(LAYERS):
        raise ValueError("expected all seven required layers")
    if not isinstance(items, list) or len(items) > 32:
        raise ValueError("invalid optional list")
    layers = []
    for layer in LAYERS:
        entry = required[layer]
        expected_project = "studio" if layer in LAYERS[:3] else project
        if (not isinstance(entry, dict) or set(entry) != {"scope", "revision", "text"}
                or entry["scope"] != expected_project):
            raise ValueError("required layer scope mismatch")
        layers.append({"layer": layer, "revision": ref(entry["revision"]),
                       "text": bounded_text(entry["text"])})
    if project == "studio":
        raise ValueError("reserved project identity")
    eligible = {}
    excluded = 0
    for item in items:
        if (not isinstance(item, dict) or set(item) != {"id", "project", "approved", "priority", "abstract"}
                or type(item["approved"]) is not bool):
            raise ValueError("invalid optional item")
        if item["project"] != project or item["approved"] is not True:
            excluded += 1
            continue
        key = ref(item["id"])
        rank = item["priority"]
        if key in eligible or type(rank) is not int or not 0 <= rank <= 100:
            raise ValueError("duplicate or invalid priority")
        eligible[key] = (rank, bounded_text(item["abstract"]))
    ordered = sorted(eligible, key=lambda x: (eligible[x][0], x))
    packet = {"project": project, "layers": layers, "optional_abstracts": []}
    needed = len(encoded(packet))
    if needed > budget:
        return None, {"status": "mandatory_does_not_fit", "mandatory_bytes": needed,
                      "omitted_for_budget": ordered, "not_eligible_count": excluded}
    omitted = []
    for key in ordered:
        proposed = {**packet, "optional_abstracts": [
            *packet["optional_abstracts"], {"id": key, "abstract": eligible[key][1]}]}
        if len(encoded(proposed)) > budget:
            omitted.append(key)
        else:
            packet = proposed
    return packet, {"status": "bounded", "wire_bytes": len(encoded(packet)),
                    "omitted_for_budget": omitted, "not_eligible_count": excluded}
