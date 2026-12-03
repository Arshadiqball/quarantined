"""A memory is kept only while it is not sitting in the contradiction bin."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['contradictionbin']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import contradictionbin

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, conflict):
    store = contradictionbin.fresh()
    contradictionbin.add_memory(store, "renewal", "March", "a")
    if conflict:
        contradictionbin.add_memory(store, "renewal", "June", "b")
    if not contradictionbin.usable(store, "renewal"):
        return _refuse("quarantined")
    return _keep(directory, store["active"]["renewal"]["value"])
