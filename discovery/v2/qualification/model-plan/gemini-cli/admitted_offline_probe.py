"""Fixed read-only launch route for the isolated proof, not for user profiles."""
import argparse
import json
from pathlib import Path

from agy_quota_probe import run
from synthetic_profile_gate import eligible_for_offline_fixture_run

FIXTURE = Path(__file__).with_name("agy-synthetic-settings.json")


def check_then_probe(binary, raw, *, runner=run):
    if not eligible_for_offline_fixture_run(raw):
        return {"launched": False, "reason": "synthetic_settings_rejected"}
    return {"launched": True, "observation": runner(binary, raw, ["usage", "--json"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviewed_agy_binary", type=Path)
    args = parser.parse_args()
    with FIXTURE.open("rb") as f:
        raw = f.read(4097)
    result = check_then_probe(str(args.reviewed_agy_binary.resolve(strict=True)), raw)
    print(json.dumps(result, indent=2))
    observation = result.get("observation", {})
    return 0 if (observation.get("code") == 1 and observation.get("sign_in_required") is True
                 and observation.get("stdout_empty") is True) else 2


if __name__ == "__main__":
    raise SystemExit(main())
