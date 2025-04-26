# BudgetBuddy

BudgetBuddy is a small, solo-friendly CLI tool to track personal income and expenses, categorize them, and get quick summaries. It favors plain files and a simple workflow over heavy dependencies.

Goals:
- Minimal setup, no DB required
- Human-readable data format (YAML/CSV)
- Handy summaries by month/category
- Extensible commands for future tweaks

This repo intentionally evolves in small, realistic commits.

## Quick Peek

```
budget add --amount 12.5 --category coffee --note "iced latte"
budget summary --month 2025-05
```

## Structure
- `budgetbuddy/` core library
- `cli.py` command-line entry
- `data/` sample storage and fixtures
- `tests/` quick smoke tests (no runtime requirement)

## License
MIT

