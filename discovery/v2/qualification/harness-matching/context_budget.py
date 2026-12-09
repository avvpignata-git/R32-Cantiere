"""Initial shape for a provider-neutral bounded context; bytes, not model tokens."""
import json


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def first_slice(required, optional_ordered, max_bytes):
    packet = {"required": required, "optional": []}
    if len(encoded(packet)) > max_bytes:
        return None, {"status": "required_does_not_fit", "omitted_count": len(optional_ordered)}
    for item in optional_ordered:
        chosen = {**packet, "optional": [*packet["optional"], item]}
        if len(encoded(chosen)) <= max_bytes:
            packet = chosen
    return packet, {"status": "bounded", "omitted_count": len(optional_ordered) - len(packet["optional"])}
