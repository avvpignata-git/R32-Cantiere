"""Check the classifications in the synthetic Google Source Validator case."""
import argparse
import json
from pathlib import Path

EXPECTED = {
    "1": "exact",
    "2": "negation_omitted",
    "3": "amount_changed",
    "4": "partial",
    "5": "source_missing",
}


EVIDENCE_ANALYST = {
    "1": "carrier_handoff",
    "2": "planned_delivery",
    "3": "reported_delivery",
    "4": "registration_absent",
    "5": "delivery_unconfirmed",
}


def check(payload, expected_answers=EXPECTED):
    if not isinstance(payload, dict) or set(payload) != set(expected_answers):
        return ["Expected exactly the five question IDs 1–5."]
    return [
        f"Question {key}: expected {expected}, got {payload[key]!r}"
        for key, expected in expected_answers.items()
        if payload[key] != expected
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("--case", choices=("source-validator", "evidence-analyst"),
                        default="source-validator")
    args = parser.parse_args()
    try:
        # Keep duplicate question IDs from being silently overwritten.
        def unique_object(pairs):
            obj = {}
            for key, value in pairs:
                if key in obj:
                    raise ValueError(f"Duplicate key: {key}")
                obj[key] = value
            return obj

        payload = json.loads(args.result.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    expected = EVIDENCE_ANALYST if args.case == "evidence-analyst" else EXPECTED
    errors = check(payload, expected)
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print("All five expected classifications matched.")


if __name__ == "__main__":
    main()
