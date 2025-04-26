from budgetbuddy.models import Entry
from budgetbuddy.store import BudgetStore
from pathlib import Path


def test_entry_roundtrip(tmp_path: Path):
    store = BudgetStore(tmp_path)
    e = Entry(amount=10.0, category="coffee", note="latte", when="2025-05-01")
    store.add(e)
    rows = list(store.load_all())
    assert rows and rows[0].category == "coffee"

