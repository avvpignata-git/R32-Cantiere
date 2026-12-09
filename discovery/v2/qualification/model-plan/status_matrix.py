"""Summarize sanitized lab probe evidence. It never certifies plans or issues consent."""
import argparse
import json
from pathlib import Path


def state(probe, provider):
    if not isinstance(probe, dict):
        return "unknown"
    if provider == "openai":
        observed = (probe.get("initialize") == "ok" and probe.get("account_read") == "auth_required"
                    and probe.get("provider_login_attempted") is False
                    and probe.get("inference_invoked") is False
                    and probe.get("network_namespace") == "isolated")
    elif provider == "google":
        observed = (probe.get("transport") == "stdio" and probe.get("session_new_empty_profile") == "auth_required"
                    and probe.get("login_attempted") is False and probe.get("prompt_sent") is False
                    and probe.get("network") == "isolated")
    elif provider == "anthropic":
        observed = (probe.get("operation") == "auth status --json" and probe.get("logged_in") is False
                    and probe.get("auth_method") == "none" and probe.get("login_attempted") is False
                    and probe.get("inference_invoked") is False and probe.get("network") == "isolated")
    else:
        observed = False
    return "native_probe_auth_required" if observed else "unknown"


def row(probe, provider):
    return {"provider": provider, "offline_observation": state(probe, provider),
            "allowance_status": "not_verified", "dispatch_allowed": False}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for name in ("openai", "google", "anthropic"):
        p.add_argument(name, type=Path)
    a = p.parse_args()
    print(json.dumps([row(json.loads(f.read_text()), k) for k,f in vars(a).items()], indent=2))
