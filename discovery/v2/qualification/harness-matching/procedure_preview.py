"""Bounded read-only preview against a trusted local procedure snapshot."""
from dataclasses import dataclass
from difflib import unified_diff
from hashlib import sha256
import re
from unicodedata import category

MAX_BYTES = 8192
MAX_LINES = 256
_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")


@dataclass(frozen=True)
class Procedure:
    scope: str
    identifier: str
    revision: str
    text: str


@dataclass(frozen=True)
class Proposal:
    scope: str
    identifier: str
    base_revision: str
    base_sha256: str
    text: str


def _lines(text):
    if type(text) is not str or len(text) > MAX_BYTES:
        raise ValueError("invalid bounded procedure text")
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("invalid UTF-8 procedure text") from None
    if len(data) > MAX_BYTES or text.count("\n") + bool(text and not text.endswith("\n")) > MAX_LINES:
        raise ValueError("invalid bounded procedure text")
    pieces = text.split("\n")
    lines = [p + "\n" for p in pieces[:-1]]
    if pieces[-1]:
        lines.append(pieces[-1])
    return data, lines


def _visible(line):
    out = []
    simple = {"\\": "\\\\", "\n": "\\n", "\r": "\\r", "\t": "\\t"}
    for ch in line:
        kind = category(ch)
        if ch in simple:
            out.append(simple[ch])
        elif kind.startswith("C") or kind.startswith("Z") and ch != " ":
            out.append(f"\\u{{{ord(ch):04X}}}")
        else:
            out.append(ch)
    return "".join(out)


def preview(baseline, proposal):
    """Render a review artifact only; this does not approve or apply changes."""
    for ident in (baseline.scope, baseline.identifier, baseline.revision,
                  proposal.scope, proposal.identifier, proposal.base_revision):
        if type(ident) is not str or len(ident) > 64 or _ID.fullmatch(ident) is None:
            raise ValueError("invalid procedure identity")
    if (proposal.scope, proposal.identifier) != (baseline.scope, baseline.identifier):
        raise ValueError("proposal does not match local procedure")
    if proposal.base_revision != baseline.revision:
        raise ValueError("procedure revision changed")
    old, old_lines = _lines(baseline.text)
    digest = sha256(old).hexdigest()
    if (type(proposal.base_sha256) is not str or len(proposal.base_sha256) != 64
            or proposal.base_sha256 != digest):
        raise ValueError("base text changed")
    new, new_lines = _lines(proposal.text)
    header = (
        "Proposta non applicata\n"
        f"Ambito: {baseline.scope} | Procedura: {baseline.identifier} | "
        f"Revisione: {baseline.revision}\n"
        f"SHA-256 vigente: {digest}\n"
        f"SHA-256 proposto: {sha256(new).hexdigest()}\n"
    )
    if new == old:
        return header + "Nessuna differenza nei byte UTF-8.\n"
    deltas = []
    for index, line in enumerate(unified_diff(
            old_lines, new_lines, fromfile="procedura-vigente", tofile="proposta",
            lineterm="")):
        if index < 2 or line.startswith("@@"):
            deltas.append(line)
        else:
            deltas.append(line[0] + _visible(line[1:]))
    return header + "Fine riga e caratteri invisibili mostrati come escape.\n" + "\n".join(deltas) + "\n"
