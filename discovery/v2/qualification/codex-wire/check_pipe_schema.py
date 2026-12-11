"""Offline conformance test; no credentials, provider or real App Server traffic."""
import json
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft7Validator

schema_dir, node = Path(sys.argv[1]), sys.argv[2]
capsule = json.loads(Path("capsule.json").read_text())
request = json.loads(subprocess.check_output(
    [node, "--input-type=module", "-e",
     "import {makeTurn} from './wire.mjs';const c=JSON.parse(process.argv[1]);"
     "console.log(JSON.stringify(makeTurn({project:'demo-a',revision:'v2'},c,'fixture_thread',1)))",
     json.dumps(capsule)], text=True))
raw = subprocess.check_output([node, "pipe_fixture.mjs"], input=json.dumps(request)+"\n", text=True)
rows = list(map(json.loads, raw.splitlines()))
assert request["method"] == "turn/start" and rows[0]["id"] == request["id"]
assert [r["method"] for r in rows[1:]] == [
    "item/agentMessage/delta", "item/completed", "turn/completed"]
cases = [
    ("TurnStartParams", request["params"], ("input",)),
    ("TurnStartResponse", rows[0]["result"], ("turn", "items")),
    ("AgentMessageDeltaNotification", rows[1]["params"], ("itemId",)),
    ("ItemCompletedNotification", rows[2]["params"], ("item", "id")),
    ("TurnCompletedNotification", rows[3]["params"], ("turn", "items")),
]
for name, frame, path in cases:
    schema = json.loads((schema_dir / "v2" / (name + ".json")).read_text())
    Draft7Validator.check_schema(schema)
    validator = Draft7Validator(schema)
    validator.validate(frame)
    mutated = json.loads(json.dumps(frame))
    obj = mutated
    for part in path[:-1]:
        obj = obj[part]
    del obj[path[-1]]
    assert not validator.is_valid(mutated), name
    print(name + ": conforms; missing " + ".".join(path) + " rejected")
