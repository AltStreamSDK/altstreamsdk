.PHONY: all format check run build
.NOTPARALLEL:

all: format check run build

format:
	uv run ruff format .

check:
	uv run ruff check .
	uv run ruff format --check .

run:
	uv run mypy src
	uv run pytest

build:
	uv build