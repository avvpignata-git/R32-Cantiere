"""Create a synthetic read-only-to-client workspace using the unchanged ArtCraft resolver."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from resolve import BINDINGS, SCOPE, TABLE, resolve

base, target = map(Path, sys.argv[1:])
practice, revision = SCOPE
scope = dict(practice=practice, revision=revision,
             method=dict(revision="m1", section="Introduzione",
                         instruction="Non modificare la sezione approvata."),
             documents={key: dict(original_sha256=fields[1], projection_sha256=fields[3],
                                  extractor=fields[4]) for key, fields in BINDINGS.items()})
def save(folder, file, value):
    (folder / file).write_text(json.dumps(value, ensure_ascii=False) + "\n", encoding="utf-8")
for source_id in TABLE:
    folder = target / source_id / "r33-lab"
    folder.mkdir(parents=True, exist_ok=False)
    save(folder, "perimetro.json", scope)
    save(folder, "pendenza.json", dict(practice=practice, revision=revision, id="pendenza-1",
                                       sourceId=source_id, executor="sim-a", cursor="verifica-prove"))
    save(folder, "riscontro.json", resolve(base, practice, revision, source_id))
