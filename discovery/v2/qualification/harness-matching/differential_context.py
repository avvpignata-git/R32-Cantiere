"""Use Python's actual scoped JSON bytes as a finite fixture encoder for Rust."""
import itertools
from pathlib import Path
import sys

from context_budget import LAYERS, encoded, select_context


PROJECT = "demo-a"


def text(value):
    replacements = {"\n": r"\n", "\r": r"\r", "\t": r"\t", "\\": r"\\", '"': r'\"'}
    return '"' + "".join(replacements.get(c, rf"\u{{{ord(c):x}}}" if ord(c) < 32 else c)
                         for c in value) + '"'


def required_layers():
    return {k: {"scope": "studio" if i < 3 else PROJECT,
                "revision": "v1", "text": f'{k}: è 🎯 \\ " \n \x00'}
            for i, k in enumerate(LAYERS)}


def item(ident, priority=10, abstract="È una fonte", project=PROJECT, approved=True):
    return {"id": ident, "project": project, "approved": approved,
            "priority": priority, "abstract": abstract}


def packet(required, ordered):
    # Independent table of actual wire representations, not selection output.
    return {"project": PROJECT, "layers": [
        {"layer": k, "revision": required[k]["revision"], "text": required[k]["text"]}
        for k in LAYERS
    ], "optional_abstracts": [{"id": x["id"], "abstract": x["abstract"]} for x in ordered]}


def generate(destination):
    root = destination.parent
    source_path = Path(__file__).with_name("context_projection.rs").resolve()
    body = [f"#[path={text(str(source_path))}] mod rust_projection;", "use rust_projection::*;"]
    required = required_layers()
    opted = (item("c", 1, "⚖" * 250), item("b", 3, 'source "b"'),
             item("a", 3, "source a \\ text"))
    hidden = (item("foreign", project="demo-b", abstract="FOREIGN"),
              item("withheld", approved=False, abstract="UNREVIEWED"))
    ordered = tuple(sorted(opted, key=lambda a: (a["priority"], a["id"])))
    base = len(encoded(packet(required, ())))
    fixtures = []
    for order in itertools.permutations(opted):
        for cap in (1, base - 1, base, base + 1,
                    len(encoded(packet(required, (ordered[1],)))),
                    len(encoded(packet(required, (ordered[1], ordered[2])))),
                    len(encoded(packet(required, ordered))) - 1,
                    len(encoded(packet(required, ordered))), 65536):
            fixtures.append((required, list(order + hidden), cap))
    bad = required_layers()
    bad["issue"]["scope"] = "alien"
    fixtures.extend([(bad, [], 4096), (required, [opted[0], opted[0]], 4096),
                     (required, [item("bad-id", 101)], 4096),
                     (required, [item("empty", abstract="")], 4096),
                     (required, list(opted), 0)])
    body.extend(f"const WIRE_{index}: &[u8] = include_bytes!({text(str((root / f'wire-{index}.json').resolve()))});"
                for index in range(8))
    # Every subsequence of the candidates, ordered by the public Rust rule.
    aliases = {}
    for mask in range(8):
        items = [x for i, x in enumerate(ordered) if mask & (1 << i)]
        (root / f"wire-{mask}.json").write_bytes(encoded(packet(required, items)))
        aliases[tuple(x["id"] for x in items)] = mask
    match_arms = [
        f'[{",".join(text(k) for k in shape)}] => Some(WIRE_{i}.to_vec()),'
        for shape, i in aliases.items()
    ]
    body.append("fn fixture_encoder(project: &str, layers: &[Layer; 7], items: &[Extra]) -> Option<Vec<u8>> {")
    body.append(f"assert_eq!(project, {text(PROJECT)});")
    for index, (key, layer) in enumerate(required.items()):
        expected_fields = ",".join(text(v) for v in (key, layer["scope"], layer["revision"], layer["text"]))
        body.append(f"assert_eq!((layers[{index}].kind, layers[{index}].scope, "
                    f"layers[{index}].revision, layers[{index}].text), ({expected_fields}));")
    for owner in ordered:
        body.append(f"for row in items.iter().filter(|r| r.id == {text(owner['id'])}) {{ "
                    f"assert_eq!(row.abstract_text, {text(owner['abstract'])}); }}")
    body.append("match items.iter().map(|row| row.id).collect::<Vec<_>>().as_slice() {")
    body.extend(match_arms)
    body.append('_ => panic!("excluded or unexpected ID reached encoder"), } }')
    for index, (req, candidates, cap) in enumerate(fixtures):
        rows = [f'Layer {{ kind: {text(k)}, scope: {text(v["scope"])}, revision: '
                f'{text(v["revision"])}, text: {text(v["text"])} }}' for k, v in req.items()]
        extras = [f'Extra {{ id: {text(x["id"])}, project: {text(x["project"])}, '
                  f'approved: {str(x["approved"]).lower()}, priority: {x["priority"]}, '
                  f'abstract_text: {text(x["abstract"])} }}' for x in candidates]
        try:
            expected, audit = select_context(PROJECT, req, candidates, cap)
            expected_wire = ("None" if expected is None else
                             f'Some(WIRE_{aliases[tuple(x["id"] for x in expected["optional_abstracts"])]}.to_vec())')
            if expected is not None:
                exact = tuple(x["id"] for x in expected["optional_abstracts"])
                assert (root / f"wire-{aliases[exact]}.json").read_bytes() == encoded(expected)
            omitted = ",".join(text(k) for k in audit["omitted_for_budget"])
            check = (f'Ok(Projection {{ wire: {expected_wire}, mandatory_bytes: {base},'
                     f' omitted_for_budget: vec![{omitted}], not_eligible_count: {audit["not_eligible_count"]} }})')
            codec = "fixture_encoder"
        except ValueError:
            check = "Err(Stop::InvalidInput)"
            codec = '|_, _, _| panic!("invalid input reached encoder")'
        body.append(f"#[test] fn differential_{index:03}() {{ "
                    f"assert_eq!(project_context({text(PROJECT)}, &[{','.join(rows)}], "
                    f"&[{','.join(extras)}], {cap}, {codec}), {check}); }}")
    destination.write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"{len(fixtures)} context cases; {len(aliases)} actual Python JSON wire fixtures")


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
