from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    lab: str
    at: int
    state: str


def parse(raw):
    if not isinstance(raw, dict):
        raise ValueError("invalid event")
    name = raw.get("lab")
    at = raw.get("at")
    state = raw.get("state")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("invalid lab")
    if not isinstance(at, int) or at < 0:
        raise ValueError("invalid timestamp")
    if state not in ("ready", "failed", "starting"):
        raise ValueError("invalid state")
    return Event(name.strip(), at, state)
