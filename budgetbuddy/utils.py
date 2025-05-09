from datetime import datetime


def month_from_iso(date_iso: str) -> str:
    return datetime.fromisoformat(date_iso).strftime("%Y-%m")

