# General Python Programming

| | |
| --- | --- |
| **Testing** | [![CI Status](https://github.com/mevans-fsi/python-programming/actions/workflows/ci.yml/badge.svg)](https://github.com/mevans-fsi/python-programming/actions/workflows/ci.yml) [![codecov](https://codecov.io/gh/mevans-fsi/python-programming/graph/badge.svg?token=X4ANDWGKUW)](https://codecov.io/gh/mevans-fsi/python-programming) |
| **Code Quality** | [![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff) [![Security: Bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit) |
| **Meta** | [![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/release/python-3120/) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) |

---

A modern Python project template with utility functions for file operations, logging, and environment management.

## Features

- **Logging Setup**: Standardized logging with console colors and file rotation.
- **File Operations**: Utilities for directory management, environment variable loading, and Git integration.
- **Modern Plumbing**: Uses `pyproject.toml` for dependency management and project configuration.
- **CI/CD Ready**: Includes configurations for GitHub Actions (linting, testing, security checks).

## Installation

To install the project in editable mode with development dependencies:

```bash
pip install -e ".[dev]"
```

## Usage

### Logging

```python
import logging
from utils.logger_setup import setup_universal_logging

setup_universal_logging(default_level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Universal logging is ready!")
```

### Environment Variables

```python
from utils.file_ops import get_env_variable

# Loads from .env if present
db_url = get_env_variable("DATABASE_URL", required=True)
```

## Development

### Running Tests

We use `pytest` for testing. To run all tests with coverage:

```bash
pytest
```

### Linting and Formatting

We use `ruff` for linting and formatting.

```bash
# Check for linting issues
ruff check .

# Apply automatic formatting
ruff format .
```

### Security Audit

To run security checks with `bandit` and `pip-audit`:

```bash
# Static analysis
bandit -c pyproject.toml -r .

# Dependency audit
pip-audit
```

## Project Structure

- `utils/`: Core utility modules for file operations and logging.
- `tests/`: Test suite using `pytest`.
- `.github/workflows/`: CI/CD pipeline definitions for GitHub Actions.
- `pyproject.toml`: Project metadata, dependency management, and tool configurations.
