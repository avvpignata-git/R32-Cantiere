"""Offline T17 demonstration of project continuity across provider adapters."""
import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class Project:
    id: str
    decision: str
    procedure_version: str
    next_step: str


class Adapter(Protocol):
    def resume(self, project: Project) -> dict: ...


@dataclass(frozen=True)
class SimulatedAdapter:
    name: str

    def resume(self, project: Project) -> dict:
        return {"adapter": self.name, "simulated": True, "context": asdict(project)}


def resume_project(path: Path, adapter: Adapter, expected_project_id: str) -> dict:
    snapshot = json.loads(path.read_text(encoding="utf-8"))
    version = snapshot.pop("schema_version", 1)
    if type(version) is not int or version != 1:
        raise ValueError("Unsupported project snapshot version.")
    project = Project(**snapshot)
    if project.id != expected_project_id:
        raise ValueError("Project snapshot does not match the requested project.")
    return adapter.resume(project)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter", required=True, choices=["antigravity", "codex"])
    parser.add_argument("--project-id", required=True)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        resumed = resume_project(args.project, SimulatedAdapter(args.adapter), args.project_id)
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(resumed))


if __name__ == "__main__":
    main()
