from __future__ import annotations

import json
from pathlib import Path
from .store import BudgetStore


def export_json(store: BudgetStore, out: Path) -> None:
    data = [
        {
            "date": e.when,
            "category": e.category,
            "amount": e.amount,
            "note": e.note,
        }
        for e in store.load_all()
    ]
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")

