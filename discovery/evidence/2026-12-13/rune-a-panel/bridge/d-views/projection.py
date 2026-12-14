"""Laboratory projection, not a queue, UI server, or transport."""
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from resolve import resolve

KEYS = {"practice", "revision", "id", "sourceId", "executor", "cursor"}
CATALOG = "https://a2ui.org/specification/v1_0/catalogs/basic/catalog.json"

def identity(value):
    return isinstance(value, str) and re.fullmatch(r"[a-z0-9-]{1,48}", value) is not None

def project(pending_file, source_root, allowed):
    raw = json.loads(pending_file.read_text(encoding="utf-8"))
    if (not isinstance(raw, dict) or set(raw) != KEYS or
            not all(identity(v) for v in raw.values()) or
            (raw["practice"], raw["revision"]) != allowed):
        raise ValueError("Pendenza non ammessa")
    r = resolve(source_root, *allowed, raw["sourceId"])
    return {
        "pending": raw["id"], "practice": r["practice"], "revision": r["revision"],
        "cursor": raw["cursor"], "source": r["id"], "document": r["document"],
        "sha256": r["original_sha256"], "locator": r["locus"], "quote": r["literal"],
        "method": r["method"]
    }

def render_wire(kind, value):
    if kind == "fixed":
        return value
    if kind == "ag-ui":
        return {"type":"STATE_SNAPSHOT", "snapshot":value}
    if kind == "mcp-apps":
        # Only the result notification, not initialized/linked or executed in an MCP host.
        return {"jsonrpc":"2.0", "method":"ui/notifications/tool-result",
                "params":{"content":[], "structuredContent":value}}
    if kind == "a2ui":
        # Only the surface lifecycle and data model. No renderer/catalog component coverage.
        return [
            {"version":"1.0","createSurface":{"surfaceId":"pending","catalogId":CATALOG,
                                               "sendDataModel":False}},
            {"version":"1.0","updateDataModel":{"surfaceId":"pending","path":"/","value":value}}
        ]
    raise ValueError("Vista ignota")

if __name__ == "__main__":
    pending, sources, practice, revision, kind = sys.argv[1:]
    value = project(Path(pending), Path(sources), (practice, revision))
    print(json.dumps(render_wire(kind, value), ensure_ascii=False, sort_keys=True,
                     separators=(",",":")))
