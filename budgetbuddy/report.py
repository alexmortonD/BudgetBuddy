from .store import BudgetStore


def monthly_breakdown(store: BudgetStore, month: str) -> list[tuple[str, float]]:
    text = store.summary(month=month)
    rows = [r.split(",", 1) for r in text.splitlines()[1:]]
    return [(k, float(v)) for k, v in rows]

