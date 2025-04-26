from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Entry:
    amount: float
    category: str
    note: str = ""
    when: Optional[str] = None  # ISO date

    def to_row(self) -> str:
        date = self.when or datetime.utcnow().date().isoformat()
        note = self.note.replace("\n", " ").strip()
        return f"{date},{self.category},{self.amount:.2f},{note}"

    @staticmethod
    def from_row(row: str) -> "Entry":
        date, category, amount, note = row.rstrip("\n").split(",", 3)
        return Entry(amount=float(amount), category=category, note=note, when=date)

