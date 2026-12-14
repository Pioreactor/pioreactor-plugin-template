PYTHON ?= python3.13
BIN := .venv/bin

.PHONY: install hooks test check build

install:
	$(PYTHON) -m venv .venv
	$(BIN)/python -m pip install -e '.[dev]'

hooks:
	$(BIN)/pre-commit install

test:
	$(BIN)/python -m pytest -q

check: test
	$(BIN)/pre-commit run --all-files

build:
	$(BIN)/python -m build --wheel
