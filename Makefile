.PHONY: fmt lint test

fmt:
	python -m pip install ruff >/dev/null 2>&1 || true
	ruff format . || true

lint:
	ruff check . || true

test:
	python -m pip install pytest >/dev/null 2>&1 || true
	pytest -q || true

