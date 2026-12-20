.PHONY: setup run check test

setup:
	uv sync --locked

run:
	uv run --locked streamlit run app.py

check:
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked pytest

test:
	uv run --locked pytest
