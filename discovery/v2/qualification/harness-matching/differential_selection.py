"""Generate one table of Rust assertions, with outputs from the Python oracle."""
import json
from dataclasses import replace
from pathlib import Path
import sys

from work_branch import Draft, WorkState, lineage, select_draft


BASE = WorkState("p", "root", "a", 9, "r7", ("decision-1", "decision-2"))
ROOTS = {
    ("p", "root"): Draft("p", None, "Originale"),
    ("p", "a"): Draft("p", "root", "Bozza A"),
    ("p", "b"): Draft("p", "root", "Bozza B"),
    ("p", "b2"): Draft("p", "b", "Appendice B"),
    ("q", "remote"): Draft("q", None, "Altro progetto"),
    ("p", "other"): Draft("p", None, "Altro incarico"),
}


def fixtures():
    for active in ("root", "a", "b", "b2", "missing", "other"):
        for target in ("root", "a", "b", "b2", "missing", "remote", "other", ""):
            for expected in (8, 9):
                yield f"grid-{active}-{target}-{expected}", replace(BASE, active=active), ROOTS, target, expected
    for name, additions, target in (
        ("wrong-project-value", {("p", "cross"): Draft("q", "root", "")}, "cross"),
        ("missing-parent", {("p", "legacy"): Draft("p", "missing", "")}, "legacy"),
        ("cycle", {("p", "x"): Draft("p", "y", ""), ("p", "y"): Draft("p", "x", "")}, "x"),
        ("self-cycle", {("p", "x"): Draft("p", "x", "")}, "x"),
        ("unicode-limit", {("p", "é" * 128): Draft("p", "root", "")}, "é" * 128),
        ("unicode-over", {("p", "é" * 129): Draft("p", "root", "")}, "é" * 129),
    ):
        yield name, BASE, {**ROOTS, **additions}, target, 9
    graph = ROOTS.copy()
    parent = "root"
    for index in range(1, 129):
        tip = f"node-{index}"
        graph[("p", tip)] = Draft("p", parent, "")
        parent = tip
    yield "depth-128", BASE, graph, "node-127", 9
    yield "depth-129", BASE, graph, "node-128", 9


def quoted(s):
    # Synthetic fixture alphabet deliberately excludes control characters.
    return json.dumps(s, ensure_ascii=False)


def case_code(i, name, state, records, target, expected):
    def id_list(ids):
        return "&[" + ",".join(quoted(i) for i in ids) + "]"

    def state_literal(value):
        return ("Selection { project: %s, root: %s, active: %s, version: %d, procedure: %s, decisions: %s }"
                % (quoted(value.project), quoted(value.root), quoted(value.active),
                   value.selection_version, quoted(value.procedure_revision), id_list(value.approved_decisions)))

    graph = []
    for (project, key), draft in records.items():
        parent = "None" if draft.parent is None else f"Some({quoted(draft.parent)})"
        graph.append(f"(({quoted(project)}, {quoted(key)}), Draft {{ project: {quoted(draft.project)}, parent: {parent} }})")
    result = ""
    try:
        changed = select_draft(state, records, expected_version=expected, target=target)
        result = f"Ok({state_literal(changed)})"
    except ValueError as exc:
        error = str(exc)
        result = "Err(Refusal::" + {
            "stale draft selection": "Stale",
            "draft does not belong to this work tree": "DifferentTree",
            "invalid project or draft": "InvalidAncestry",
            "invalid draft ancestry": "InvalidAncestry",
            "draft unavailable in project": "DraftUnavailable",
        }[error] + ")"
    try:
        ancestors = id_list([key for key, _ in lineage(state.project, records, target)])
        check = f"assert_eq!(lineage(before.project, &catalog, {quoted(target)}).unwrap(), {ancestors});"
    except ValueError:
        check = f"assert!(lineage(before.project, &catalog, {quoted(target)}).is_err());"
    return f"""#[test]
fn differential_{i:03}() {{
    let catalog = Catalog::from([{','.join(graph)}]);
    let saved = catalog.clone();
    let before = {state_literal(state)};
    assert_eq!(select(&before, &catalog, {quoted(target)}, {expected}), {result}, {quoted(name)});
    {check}
    assert_eq!(before, {state_literal(state)});
    assert_eq!(catalog, saved);
}}
"""


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    path = Path(__file__).with_name("work_selection.rs").resolve()
    cases = list(fixtures())
    header = f"#[path={quoted(str(path))}] mod rust_selection;\nuse rust_selection::*;\n"
    destination.write_text(header + "".join(case_code(i, *c) for i, c in enumerate(cases)), encoding="utf-8")
    print(f"Generated {len(cases)} differential cases from Python")
