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


def resume_project(path: Path, adapter: Adapter) -> dict:
    project = Project(**json.loads(path.read_text(encoding="utf-8")))
    return adapter.resume(project)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter", required=True, choices=["antigravity", "codex"])
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    print(json.dumps(resume_project(args.project, SimulatedAdapter(args.adapter))))


if __name__ == "__main__":
    main()
