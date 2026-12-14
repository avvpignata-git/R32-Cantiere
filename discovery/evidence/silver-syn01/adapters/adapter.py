"""Two offline projections of one pinned synthetic method; no service calls."""
import argparse
import hashlib
from pathlib import Path

CASE = "SYN-01"
REVISION = "902c39f749d3beaa08c88733a0fcb191019bf8f2"
DIGEST = "4b1772dd5e3278536edb4a332cb5d12a4acc8c85ead9daf8a18f0c9abe75ea18"
RULES = tuple(x.encode("utf-8") for x in (
    "Conserva conclusioni e originali.",
    "Se manca una fonte sospendi il relativo confronto.",
))
HEADER = (
    "---\n"
    "name: silver-replica-sintetica\n"
    "description: Metodo di prova per la replica sintetica SYN-01; non usare su pratiche reali.\n"
    "---\n\n"
).encode()
AGENT = "silver-replica-sintetica/SKILL.md"
GOOGLE = "google/Richiesta.txt"


def canonical(root, case, revision):
    if case != CASE or revision != REVISION:
        raise ValueError("pratica o revisione non assegnata")
    source = root / "Metodo" / "Richiesta.txt"
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("impronta della richiesta diversa")
    return data


def render(data):
    return {AGENT: HEADER + data + b"\n", GOOGLE: data}


def verify(expected, files):
    if set(files) != {AGENT, GOOGLE}:
        raise ValueError("proiezioni mancanti o estranee")
    agent, google = files[AGENT], files[GOOGLE]
    if not agent.startswith(HEADER) or not agent.endswith(b"\n"):
        raise ValueError("intestazione o delimitazione Agent Skills diversa")
    instructions = agent[len(HEADER):-1]
    if instructions != expected or google != expected:
        raise ValueError("istruzioni non identiche alla fonte")
    if any(instructions.count(rule) != 1 for rule in RULES):
        raise ValueError("prescrizione assente o duplicata")
    return instructions, google


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("verb", choices=["render", "check"])
    parser.add_argument("source_root", type=Path)
    parser.add_argument("projection_root", type=Path)
    parser.add_argument("--case", required=True)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    expected = canonical(args.source_root, args.case, args.revision)
    target = args.projection_root.resolve()
    source = args.source_root.resolve()
    if target == source or target in source.parents or source in target.parents:
        parser.error("usa una destinazione distinta e non sovrapposta")
    if args.verb == "render":
        target.mkdir(exist_ok=False, parents=True)
        for key, value in render(expected).items():
            entry = target / key
            entry.parent.mkdir(exist_ok=True, parents=True)
            with entry.open("xb") as file:
                file.write(value)
    actual = {p.relative_to(target).as_posix(): p.read_bytes()
              for p in target.rglob("*") if p.is_file()}
    agent, google = verify(expected, actual)
    print(f"Agent Skills {len(agent)} byte; Google {len(google)} byte; SHA-256 {DIGEST}")


if __name__ == "__main__":
    main()
