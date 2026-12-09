"""Model-plan admission experiment; returns a decision, never dispatches."""
from dataclasses import dataclass
from enum import Enum

class Decision(str,Enum):
    NOT_VERIFIED="not_verified"
    AUTH_REQUIRED="auth_required"
    CONSENT_REQUIRED="consent_required"
    PAID_OR_UNKNOWN="paid_or_unknown"
    QUOTA_LIMITED="quota_limited"
    ELIGIBLE_FOR_MANUAL_SMOKE="eligible_for_manual_smoke"

@dataclass(frozen=True)
class Evidence:
    source: str
    native_account: bool
    plan_consent: bool
    billing_path: str
    paid_overage_disabled: bool
    quota_state: str
    user_selected_provider: bool

def codex_account_probe(message):
    """Treat account status as distinct from entitlement or spend approval."""
    if type(message.get("id")) is not int or message["id"]!=1 or "error" in message:
        return Decision.NOT_VERIFIED
    result=message.get("result")
    if not isinstance(result,dict) or result.get("requiresOpenaiAuth") is not True:
        return Decision.NOT_VERIFIED
    if "account" in result and result["account"] is None:
        return Decision.AUTH_REQUIRED
    return Decision.NOT_VERIFIED

def admit(e: Evidence):
    if e.source!="manual_verified" or e.user_selected_provider is not True:
        return Decision.NOT_VERIFIED
    if e.native_account is not True:
        return Decision.AUTH_REQUIRED
    if e.plan_consent is not True:
        return Decision.CONSENT_REQUIRED
    if e.billing_path!="included_plan" or e.paid_overage_disabled is not True:
        return Decision.PAID_OR_UNKNOWN
    if e.quota_state=="exhausted":
        return Decision.QUOTA_LIMITED
    if e.quota_state!="available":
        return Decision.NOT_VERIFIED
    return Decision.ELIGIBLE_FOR_MANUAL_SMOKE
