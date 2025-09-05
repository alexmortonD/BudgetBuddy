#!/usr/bin/env python3
import argparse
from pathlib import Path
from budgetbuddy.store import BudgetStore
from budgetbuddy.models import Entry


def get_store(data_dir: Path) -> BudgetStore:
    data_dir.mkdir(parents=True, exist_ok=True)
    return BudgetStore(data_dir)


def main():
    parser = argparse.ArgumentParser(prog="budget", description="BudgetBuddy CLI")
    parser.add_argument("command", choices=["add", "summary", "list", "export"], help="Action to perform")
    parser.add_argument("--amount", type=float)
    parser.add_argument("--category", type=str)
    parser.add_argument("--note", type=str, default="")
    parser.add_argument("--when", type=str, help="ISO date, e.g. 2025-05-02")
    parser.add_argument("--month", type=str, help="YYYY-MM for summary")
    parser.add_argument("--data-dir", type=Path, default=Path("data"))

    args = parser.parse_args()
    store = get_store(args.data_dir)

    if args.command == "add":
        if args.amount is None or args.category is None:
            parser.error("add requires --amount and --category")
        e = Entry(amount=args.amount, category=args.category, note=args.note, when=args.when)
        store.add(e)
        print("added", e.to_row())
    elif args.command == "list":
        for e in store.load_all():
            print(e.to_row())
    elif args.command == "summary":
        print(store.summary(month=args.month))
    elif args.command == "export":
        from budgetbuddy.export import export_json
        out = args.data_dir / "export.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        export_json(store, out)
        print("wrote", out)


if __name__ == "__main__":
    main()
