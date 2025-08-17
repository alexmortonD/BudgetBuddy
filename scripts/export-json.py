#!/usr/bin/env python3
from pathlib import Path
from budgetbuddy.store import BudgetStore
from budgetbuddy.export import export_json


def main():
    store = BudgetStore(Path("data"))
    out = Path("data/export.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    export_json(store, out)
    print("wrote", out)


if __name__ == "main__":
    main()

