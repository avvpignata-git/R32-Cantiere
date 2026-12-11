"""Model-free lifecycle contract tests against Codex v2 schema files."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from jsonschema import Draft7Validator
from probe_empty_thread import is_empty_thread, thread_start_params

schema_dir = Path(sys.argv[1]) / "v2"
project = Path.cwd()
request = thread_start_params(project)
response = {
    "approvalPolicy": "never", "approvalsReviewer": "user", "cwd": str(project),
    "model": "fixture", "modelProvider": "fixture",
    "sandbox": {"type": "readOnly", "networkAccess": False},
    "thread": {
        "cliVersion": "fixture", "createdAt": 0, "cwd": str(project),
        "ephemeral": True, "id": "test_only", "modelProvider": "fixture",
        "preview": "", "projectId": None, "sessionId": "test_only",
        "source": "appServer", "status": {"type": "idle"}, "turns": [], "updatedAt": 0,
    },
}


def validator(name):
    schema = json.loads((schema_dir / (name + ".json")).read_text())
    Draft7Validator.check_schema(schema)
    return Draft7Validator(schema)


params = validator("ThreadStartParams")
params.validate(request)
assert not params.is_valid(dict(request, sandbox="fictional-sandbox"))
result = validator("ThreadStartResponse")
result.validate(response)
assert is_empty_thread(response, project)
missing_turns = deepcopy(response)
del missing_turns["thread"]["turns"]
assert not result.is_valid(missing_turns)
network = deepcopy(response)
network["sandbox"]["networkAccess"] = True
foreign = deepcopy(response)
foreign["cwd"] = str(project / "other-project")
for variant in (network, foreign):
    result.validate(variant)
    assert not is_empty_thread(variant, project)
print("ThreadStartParams: valid; unsupported sandbox rejected by schema")
print("ThreadStartResponse: valid; missing turn list rejected by schema")
print("Valid schema alone is insufficient: network-enabled and different cwd rejected by probe")
