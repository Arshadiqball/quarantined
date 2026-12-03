"""contradictionbin — conflicting memories stay unused until resolved."""
from __future__ import annotations


def fresh() -> dict:
    return {"active": {}, "bin": []}


def add_memory(store: dict, key: str, value: str, source: str) -> str:
    if not key.strip() or not value.strip() or not source.strip():
        raise ValueError("key, value, and source required")
    if any(item["key"] == key for item in store["bin"]):
        raise RuntimeError("key is quarantined")
    if key not in store["active"]:
        store["active"][key] = {"value": value, "source": source}
        return "stored"
    if store["active"][key]["value"] == value:
        return "same"
    old = store["active"].pop(key)
    store["bin"].append({"key": key, "a": old, "b": {"value": value, "source": source}})
    return "quarantined"


def usable(store: dict, key: str) -> bool:
    if any(item["key"] == key for item in store["bin"]):
        return False
    return key in store["active"]


def resolve(store: dict, key: str, winner: str) -> None:
    matches = [item for item in store["bin"] if item["key"] == key]
    if len(matches) != 1:
        raise KeyError(key)
    item = matches[0]
    choices = {item["a"]["value"]: item["a"], item["b"]["value"]: item["b"]}
    if winner not in choices:
        raise ValueError("winner must be one of the conflicting values")
    store["bin"] = [row for row in store["bin"] if row["key"] != key]
    store["active"][key] = choices[winner]
