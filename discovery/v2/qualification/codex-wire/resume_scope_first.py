"""First localhost turn acceptance check. No storage or permissions policy."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scope:
    project: str
    revision: str


def accept_after_reply(dispatched, current, correlated_text):
    if current() != dispatched:
        return None
    return correlated_text


if __name__ == "__main__":
    sent = Scope("demo-a", "v2")
    current = [sent]
    read = lambda: current[0]
    assert accept_after_reply(sent, read, "fixture") == "fixture"
    current[0] = Scope("demo-a", "v3")  # The fixture will flip this after receiving the request.
    assert accept_after_reply(sent, read, "fixture") is None
    current[0] = Scope("demo-b", "v2")
    assert accept_after_reply(sent, read, "fixture") is None
    print("Fixed callback: same revision accepts; changed project or revision drops reply.")
