"""Offline two-target projection, not a Google or Codex client."""
import hashlib
import json
from pathlib import Path
import re
import sys

TARGETS = ("agent-skills", "studio")
REFERENCE = "references/synthetic-register.txt"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_resource(root, expected_revision):
    source = (root / "resource.json").read_bytes()
    item = json.loads(source)
    if type(item.get("revision")) is not int or item["revision"] != expected_revision or item.get("state") != "synthetic-current":
        raise ValueError("resource not current")
    for field in ("id", "identity", "description", "prescription", "procedure"):
        value = item.get(field)
        if not isinstance(value, str) or not value.strip() or any(ch in value for ch in "\r\n"):
            raise ValueError(f"invalid {field}")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item["id"]) or len(item["id"]) > 64:
        raise ValueError("invalid skill name")
    dep = item["dependency"]
    if dep.get("id") != "synthetic-register" or dep.get("path") != REFERENCE:
        raise ValueError("unknown dependency")
    content = (root / REFERENCE).read_bytes()
    if sha(content) != dep.get("sha256"):
        raise ValueError("dependency bytes differ")
    return item, sha(source), content


def project(root, expected_revision, target):
    item, source_hash, content = read_resource(root, expected_revision)
    if target not in TARGETS:
        raise ValueError("unknown target")
    name = item["id"]
    method = (
        f"# {item['identity']}\n\n"
        f"Resource: {name}, revision {item['revision']}\n\n"
        f"## Required instruction\n\n{item['prescription']}\n\n"
        f"## Procedure\n\n{item['procedure']}\n\n"
    )
    dep = item["dependency"]
    manifest = dict(resource=name, source_sha256=source_hash, revision=item["revision"],
                    dependency=dict(dep), model="unbound", target=target)
    if target == "agent-skills":
        description = json.dumps(item["description"],ensure_ascii=False)
        text = f"---\nname: {name}\ndescription: {description}\n---\n\n"+method
        text += f"Read [{dep['id']}]({REFERENCE}) before evaluating the quote.\n"
        files = {f"{name}/SKILL.md":text.encode(), f"{name}/{REFERENCE}":content}
        manifest["binding"]="bundled-and-hash-checked"
    else:
        text = method+f"Required source: {dep['id']}. Stop if the approved source is not bound.\n"
        text += "Lab only: bind and verify the single synthetic Drive link before activation.\n"
        files = {"studio.md":text.encode()}
        manifest["binding"]="unbound-drive-reference"
        manifest["ready_to_run"]=False
    files["r33-portability-receipt.json"]=(json.dumps(manifest,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
    return files


def verify(root, expected_revision, target, output):
    expected = project(root, expected_revision, target)
    actual = {p.relative_to(output).as_posix():p.read_bytes() for p in output.rglob("*") if p.is_file()}
    if expected != actual:
        raise ValueError("projection altered, incomplete or stale")


if __name__ == "__main__":
    _, root, revision, target, dest = sys.argv
    dest=Path(dest)
    dest.mkdir(parents=True,exist_ok=False)
    for name,value in project(Path(root),int(revision),target).items():
        p=dest/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(value)
    verify(Path(root),int(revision),target,dest)
