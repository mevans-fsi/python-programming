"""
file_ops.py

This module provides utility functions for handling file operations commonly
needed in data processing workflows, including compression, encryption,
directory management, file movement, extraction, and data import.

It supports operations such as:
- Creating password-protected ZIP archives.
- Reading from .env file.
- Copying, moving, and renaming files.
- Creating directories safely.
- Unzipping CSV files from archives.
- Reading Excel files into pandas DataFrames.
- Retrieving and sorting files by name or creation date.
"""

import logging
import os
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from git import InvalidGitRepositoryError, NoSuchPathError, Repo

logger = logging.getLogger(__name__)

_ENV_LOADED = False


def create_directory(directory: str) -> None:
    """
    Creates a directory if it doesn't exist.

    Args:
        directory (str): The path to the directory to be created.
    """
    if not os.path.exists(directory):
        os.makedirs(directory)


def create_directories(directories: List[str] = None) -> None:
    """
    Creates multiple directories if they don't exist. Creates input and output
    directories by default.

    Args:
        directories (list): A list of directory paths to be created.
    """
    if directories is None:
        directories = ["input", "output"]

    for directory in directories:
        create_directory(directory)


class MissingEnvironmentVariable(RuntimeError):
    pass


def load_env_once() -> None:
    """
    Load .env file from project root if it exists.
    Does NOT override existing environment variables.
    Safe to call multiple times.
    """
    global _ENV_LOADED

    if _ENV_LOADED:
        return

    env_path = Path(__file__).resolve().parent.parent / ".env"

    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=False)
        logger.info("Loaded .env from %s", env_path)
    else:
        logger.info("No .env found at %s (this is normal in CI)", env_path)

    _ENV_LOADED = True


def get_env_variable(
    name: str,
    *,  # Forces subsequent parameters to be passed by name
    required: bool = True,
    default=None,
    redact: bool = True,
) -> str:
    """
    Fetch an environment variable with strong diagnostics.

    Args:
        name: Variable name
        required: If True, crash if missing
        default: Value to return if missing and not required
        redact: Hide value in logs (for secrets)

    Returns:
        Environment variable value

    Raises:
        MissingEnvironmentVariable if required and missing
    """

    load_env_once()

    value = os.environ.get(name)

    if value is None:
        if required:
            logger.critical(
                "Missing required environment variable: %s\n"
                "This usually means:\n"
                "  - Key Vault variable group not mapped with env:\n"
                "  - Secret name mismatch\n"
                "  - Local .env not loaded\n",
                name,
            )
            raise MissingEnvironmentVariable(name)
        return default

    if not redact:
        logger.debug("Loaded env var %s = %s", name, value)
    else:
        logger.debug("Loaded env var %s = [REDACTED]", name)

    return value


def get_git_root(path: str = None):
    """Returns the root directory of the Git repository that contains the given path."""
    if path is None:
        path = os.getcwd()
    logger.debug("Getting git root for %s", path)
    try:
        # search_parent_directories finds the .git folder by walking up the tree
        git_repo = Repo(path, search_parent_directories=True)
        git_root = git_repo.git.rev_parse("--show-toplevel")
        return git_root
    except (InvalidGitRepositoryError, NoSuchPathError):
        # These are the expected "failures" if the path isn't in a repo
        return None
    except Exception as e:
        # Optional: Catch other unexpected errors but log them so you know what happened
        print(f"An unexpected error occurred: {e}")
        return None
