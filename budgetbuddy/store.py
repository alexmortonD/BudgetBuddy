from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List

from .models import Entry


class BudgetStore:
    def __init__(self, root: Path):
        self.root = root
        self.csv = self.root / "entries.csv"

    def add(self, entry: Entry) -> None:
        self.csv.parent.mkdir(parents=True, exist_ok=True)
        with self.csv.open("a", encoding="utf-8") as f:
            f.write(entry.to_row() + "\n")

    def load_all(self) -> Iterable[Entry]:
        if not self.csv.exists():
            return []
        rows: List[Entry] = []
        with self.csv.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                rows.append(Entry.from_row(line))
        return rows

    def summary(self, month: str | None = None) -> str:
        entries = list(self.load_all())
        if month:
            entries = [e for e in entries if (e.when or "").startswith(month)]

        total = sum(e.amount for e in entries)
        by_cat = defaultdict(float)
        for e in entries:
            by_cat[e.category] += e.amount

        lines = [f"total,{total:.2f}"]
        for cat, amt in sorted(by_cat.items()):
            lines.append(f"{cat},{amt:.2f}")
        return "\n".join(lines)

