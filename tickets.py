"""Ticket creation and status tracking, stored in tickets.json."""
import json
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).parent / "tickets.json"


def _load():
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {}


def create(issue, priority="Normal"):
    data = _load()
    tid = f"HR{len(data) + 1:03d}"
    data[tid] = {"issue": issue, "priority": priority, "status": "Open",
                 "created": datetime.now().strftime("%Y-%m-%d %H:%M")}
    FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return tid


def status(tid):
    return _load().get(tid.upper())
