.PHONY: help install dev-install lint format test type-check docs clean pre-commit

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "Targets:"
	@echo "  install      Install the package and production dependencies"
	@echo "  dev-install  Install the package in editable mode with all dev dependencies"
	@echo "  lint         Run ruff for linting"
	@echo "  format       Run ruff for formatting"
	@echo "  type-check   Run mypy for static type checking"
	@echo "  test         Run tests with coverage"
	@echo "  docs         Generate sphinx documentation"
	@echo "  pre-commit   Run pre-commit hooks on all files"
	@echo "  clean        Remove build artifacts and cache files"

install:
	pip install .

dev-install:
	pip install -e ".[dev,sphinx]"
	pre-commit install

lint:
	ruff check .

format:
	ruff format .

type-check:
	mypy .

test:
	pytest

docs:
	export PYTHONPATH=$${PYTHONPATH}:. && sphinx-build -M html source build

pre-commit:
	pre-commit run --all-files

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .mypy_cache/
	rm -rf .pytest_cache/
	rm -rf .ruff_cache/
	rm -f .coverage
	rm -f coverage.xml
	rm -rf htmlcov/
	find . -type d -name "__pycache__" -exec rm -rf {} +
