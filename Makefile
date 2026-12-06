.PHONY: default all format check run build coverage
.NOTPARALLEL:

default: format check run build

all: format check run build coverage

format:
	uv run ruff check . --fix
	uv run ruff format .

check:
	uv run ruff check .
	uv run ruff format --check .

run:
	uv run mypy src
	uv run pytest

build:
	uv build

coverage:
	uv run pytest --cov=altstreamsdk --cov-report=term-missing