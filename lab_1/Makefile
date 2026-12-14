PYTHON ?= python
.PHONY: run lint format format-check typecheck test fullcheck fulltest precommit
run:
	$(PYTHON) quality_demo.py
lint:
	ruff check .
format:
	ruff format .
format-check:
	ruff format --check .
typecheck:
	pyright
test:
	$(PYTHON) -m pytest -q
fullcheck: lint format-check typecheck
fulltest: fullcheck test
precommit:
	pre-commit install --hook-type pre-commit --hook-type pre-push
