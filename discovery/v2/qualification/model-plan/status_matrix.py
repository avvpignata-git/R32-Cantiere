"""Historical offline probe summaries only. No account access or dispatch."""
import argparse
import hashlib
import json
from pathlib import Path

CAP = 8192
BASE = Path("discovery/evidence/2026-12-09/model-plan")
# Immutable reviewed bytes. An updated probe requires a new reviewed entry.
PINS = {
    "openai": ("evidence.json", "d858cb32f76c1075d6816687201a8cf109036481c247cdfbf358d094a0b8a1d4",
               "6447f4bf8a774c395ef6c33d0200e2a95503fcf6", None, None),
    "google": ("agy-probe.json", "1583eb2b461c0521025e1b294d22c7db80d793e651fca4eb7bbdb492586150a0",
               "424874d8f2f0e69b781cd858499f2a1611e5a4c1", "binary_version", "1.5.27"),
    "anthropic": ("claude-probe.json", "cbb936e1f2b4b0873bd06f56ad870ce56c64ee4ee11bc5cce12de6f23b5af478",
                  "a7d5f3e64c3ae00d96895d9ed031460d971e4afe", "version", "2.1.332"),
}

EXPECT = {
    "openai": {"initialize": "ok", "account_read": "auth_required", "provider_login_attempted": False,
               "inference_invoked": False, "network_namespace": "isolated"},
    "google": {"transport": "stdio", "protocol": 1, "error_code": -32000,
               "session_new_empty_profile": "auth_required", "login_attempted": False,
               "prompt_sent": False, "network": "isolated", "subscription_billing_verified": False},
    "anthropic": {"operation": "auth status --json", "logged_in": False, "auth_method": "none",
                  "exit_status": 1, "login_attempted": False, "inference_invoked": False,
                  "network": "isolated", "subscription_billing_verified": False},
}


def matches(probe, provider):
    return isinstance(probe, dict) and all(
        type(probe.get(k)) is type(v) and probe[k] == v for k, v in EXPECT[provider].items()
    )


def classify(path, provider):
    _, digest, _, version_key, version = PINS[provider]
    try:
        with path.open("rb") as f:
            raw = f.read(CAP + 1)
    except FileNotFoundError:
        return "evidence_missing"
    except OSError:
        return "evidence_unreadable"
    if len(raw) > CAP:
        return "evidence_oversized"
    if hashlib.sha256(raw).hexdigest() != digest:
        return "evidence_not_reviewed"
    # Decode only the exact, bounded artifact reviewed above.
    try:
        probe = json.loads(raw.decode("utf-8"))
    except (ValueError, RecursionError):
        return "evidence_invalid"
    if not matches(probe, provider) or (version_key and probe.get(version_key) != version):
        return "evidence_invalid"
    return "native_probe_auth_required"


def row(root, provider):
    name, _, commit, _, version = PINS[provider]
    status = classify(root / BASE / name, provider)
    reviewed = status == "native_probe_auth_required"
    return {"provider": provider, "offline_observation": status,
            "evidence_kind": "historical_offline" if reviewed else None,
            "evidence_commit": commit if reviewed else None,
            "reported_binary_version": version if reviewed else None,
            "current_transport": "not_checked", "current_authentication": "not_checked",
            "allowance_status": "not_verified", "overage_status": "not_verified", "dispatch_allowed": False,
            "next_action": ("verify_native_client_locally_then_verify_plan_and_overages"
                            if reviewed else "restore_or_review_offline_evidence")}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    args = p.parse_args()
    print(json.dumps([row(args.root, provider) for provider in PINS], indent=2))
