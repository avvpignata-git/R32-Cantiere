"""Measure actual file reads in a small staged-context lab, not a model."""
from contextlib import contextmanager
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from context_budget import ref
from research_coverage import load_fixture


class WalkStopped(ValueError):
    pass


class Reads:
    def __init__(self, root, byte_cap=65536):
        self.root = root
        self.byte_cap = byte_cap
        self.trace = []

    def read(self, area, name):
        key = f"{area}/{ref(name)}"
        try:
            path = self.root / key
            if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
                raise OSError()
            with path.open("rb") as f:
                data = f.read(min(8193, self.byte_cap - self.byte_count + 1))
        except OSError:
            raise WalkStopped("materiale-richiesto-non-disponibile") from None
        self.trace.append((key, len(data)))
        if len(data) > 8192 or self.byte_count > self.byte_cap:
            raise WalkStopped("limite-lettura")
        return data

    @property
    def byte_count(self):
        return sum(size for _, size in self.trace)


def plan(reader, task):
    try:
        index = json.loads(reader.read("catalogo", "ingresso"))
        collection = ref(index[ref(task)])
        row = json.loads(reader.read("catalogo", collection))
        policy = ref(row["regola"])
        sources = row["fonti"]
        if (type(sources) is not list or not 1 <= len(sources) <= 16
                or len(set(ref(key) for key in sources)) != len(sources)):
            raise ValueError()
    except WalkStopped:
        raise
    except (ValueError, KeyError, TypeError):
        raise WalkStopped("percorso-non-valido") from None
    return policy, sources


def progressive(reader, task):
    policy, sources = plan(reader, task)
    rule = reader.read("regole", policy)
    docs = {key: reader.read("fonti", key) for key in sources}
    return rule, docs


def eager(reader, task, inventory):
    """Same selector, but loads the whole body into memory before selection."""
    policy, sources = plan(reader, task)
    rule = reader.read("regole", policy)
    all_docs = {key: reader.read("fonti", key) for key in inventory}
    try:
        return rule, {key: all_docs[key] for key in sources}
    except KeyError:
        raise WalkStopped("materiale-richiesto-non-disponibile") from None


@contextmanager
def fixture():
    # The catalog and the independently labelled relevant sources serve different roles.
    corpus = load_fixture()["documents"]
    rows = {
        "ingresso": {"decorrenza": "pratica-a", "integrita": "pratica-b"},
        "pratica-a": {"regola": "studio", "fonti": ["a-regola", "a-negativa", "a-sinonimo", "a-parafrasi"]},
        "pratica-b": {"regola": "studio", "fonti": ["b-regola", "b-negativa", "b-sinonimo"]},
    }
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for area in ("catalogo", "regole", "fonti"):
            (root / area).mkdir()
        for key, row in rows.items():
            (root / "catalogo" / key).write_text(json.dumps(row, separators=(",", ":")), encoding="utf-8")
        (root / "regole/studio").write_text("Tenere distinti riscontri e verifiche aperte.\n", encoding="utf-8")
        for key, content in corpus.items():
            (root / "fonti" / key).write_text(content, encoding="utf-8")
        yield root, tuple(sorted(corpus))


if __name__ == "__main__":
    with fixture() as (root, inventory):
        for task in ("decorrenza", "integrita"):
            pr, all_ = Reads(root), Reads(root)
            a, b = progressive(pr, task), eager(all_, task, inventory)
            if a != b:
                raise SystemExit("materiali diversi")
            for label, reader in (("indice", pr), ("caricamento integrale", all_)):
                print(f"{task}: {label}: {len(reader.trace)} file, {reader.byte_count} byte")
            print("  Riscontri:", ", ".join(a[1]))
