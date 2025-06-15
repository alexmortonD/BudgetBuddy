from pathlib import Path
from budgetbuddy.store import BudgetStore
from budgetbuddy.models import Entry
from budgetbuddy.report import monthly_breakdown


def test_summary_month_filter(tmp_path: Path):
    s = BudgetStore(tmp_path)
    s.add(Entry(amount=5, category="coffee", when="2025-05-02"))
    s.add(Entry(amount=7, category="coffee", when="2025-06-02"))
    text = s.summary(month="2025-05")
    assert text.splitlines()[0].startswith("total,")
    cats = dict(monthly_breakdown(s, "2025-05"))
    assert cats.get("coffee", 0) == 5

