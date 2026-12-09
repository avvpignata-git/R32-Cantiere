"""Experimental, pure decision; cannot launch a model or authorize paid activity."""
from dataclasses import dataclass

ROUTES = {
    "openai": "codex-native-plan",
    "google": "antigravity-personal-oauth",
    "anthropic": "claude-code-native-plan",
}
MAX_AGE_SECONDS = 600


@dataclass(frozen=True)
class Receipt:
    provider: str
    native_route: str
    profile_ref: str
    checked_at: int
    consent_for_one_synthetic_turn: bool
    entitlement_verified: bool
    extra_charges_disabled: bool
    included_quota_available: bool
    explicit_api_credentials_absent: bool
    evidence_kind: str


def eligible(receipt, provider, profile_ref, now):
    return (
        provider in ROUTES
        and receipt.provider == provider
        and receipt.native_route == ROUTES[provider]
        and bool(profile_ref)
        and receipt.profile_ref == profile_ref
        and type(now) is int and type(receipt.checked_at) is int
        and 0 <= now - receipt.checked_at <= MAX_AGE_SECONDS
        and receipt.evidence_kind == "human-checked-current-settings"
        and receipt.consent_for_one_synthetic_turn is True
        and receipt.entitlement_verified is True
        and receipt.extra_charges_disabled is True
        and receipt.included_quota_available is True
        and receipt.explicit_api_credentials_absent is True
    )
