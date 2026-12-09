"""Generate a navigable read-only HTML view from a synthetic Frame."""
import argparse
from html import escape
import json
from pathlib import Path
import re

SECTIONS = {"event": "Cronologia", "issue": "Questioni", "source": "Fonti"}


def render(frame):
    entries = frame["entries"]
    by_id = {}
    backlinks = {}
    for entry in entries:
        identifier = entry["id"]
        if not re.fullmatch(r"[a-z][a-z0-9-]*", identifier) or identifier in by_id:
            raise ValueError(f"Invalid or duplicate ID: {identifier}")
        if entry["kind"] not in SECTIONS:
            raise ValueError(f"Unknown kind: {entry['kind']}")
        by_id[identifier] = entry
        backlinks[identifier] = []

    for entry in entries:
        for target in entry["links"]:
            if target not in by_id:
                raise ValueError(f"Unknown target: {target}")
            backlinks[target].append(entry["id"])

    title = escape(frame["title"])
    parts = ['<!doctype html><html lang="it"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             f'<title>{title}</title>',
             '<style>body{font:1rem/1.6 system-ui;max-width:48rem;margin:auto;padding:2rem;color:#202b31;background:#faf9f5}'
             'article{border-top:1px solid #ccc;padding-bottom:1rem}a{color:#145c63}nav a{margin-right:1rem}'
             'article:target{outline:2px solid #145c63;outline-offset:.4rem}</style>',
             f'<main><h1>{title}</h1>', '<nav aria-label="Sezioni">']
    parts.extend(f'<a href="#section:{kind}">{label}</a>' for kind, label in SECTIONS.items())
    parts.append('</nav>')
    for kind, label in SECTIONS.items():
        parts.append(f'<section id="section:{kind}"><h2>{label}</h2>')
        for entry in entries:
            if entry["kind"] != kind:
                continue
            identifier = entry["id"]
            parts.append(f'<article id="{identifier}"><h3>{escape(entry["label"])}</h3>')
            parts.append(f'<p>{escape(entry["text"])}</p>')
            if kind == "source":
                parts.append(f'<p>{escape(entry["revision"])} · {escape(entry["locator"])}</p>')
            related = dict.fromkeys(entry["links"] + backlinks[identifier])
            if related:
                parts.append('<ul aria-label="Collegamenti">')
                for target in related:
                    parts.append(f'<li><a href="#{target}">{escape(by_id[target]["label"])}</a></li>')
                parts.append('</ul>')
            parts.append('</article>')
        parts.append('</section>')
    parts.append('</main></html>')
    return '\n'.join(parts) + '\n'


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frame", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        frame = json.loads(args.frame.read_text(encoding="utf-8"))
        html = render(frame)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{args.frame}: {error}\n")
    try:
        args.output.write_text(html, encoding="utf-8")
    except OSError as error:
        parser.exit(1, f"{args.output}: {error}\n")
