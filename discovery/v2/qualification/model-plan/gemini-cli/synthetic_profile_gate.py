"""Validate the exact project-owned synthetic fixture before launch, not live settings."""
import json

DENY = {"read_file(*)", "write_file(*)", "read_url(*)", "execute_url(*)",
        "download_url(*)", "command(*)", "mcp(*)"}


def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate key")
        out[key] = value
    return out


def eligible_for_offline_fixture_run(raw):
    if not isinstance(raw, bytes) or len(raw) > 4096:
        return False
    try:
        p = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
        if not isinstance(p, dict) or set(p) != {"agentMode", "toolPermission", "useG1Credits",
                                                "allowNonWorkspaceAccess", "permissions"}:
            return False
        perms = p["permissions"]
        if not isinstance(perms, dict) or set(perms) != {"deny"}:
            return False
        deny = perms["deny"]
        return (p["agentMode"] == "" and p["toolPermission"] == "strict"
                and p["useG1Credits"] is False and p["allowNonWorkspaceAccess"] is False
                and isinstance(deny, list) and all(isinstance(v, str) for v in deny)
                and len(deny) == len(DENY) and set(deny) == DENY)
    except (ValueError, RecursionError):
        return False
