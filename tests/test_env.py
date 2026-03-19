import logging
import os

import pytest

from utils.file_ops import create_directories, get_env_variable, get_git_root
from utils.logger_setup import setup_universal_logging


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    setup_universal_logging(default_level=logging.DEBUG)


def test_create_directories():
    create_directories()
    assert os.path.isdir("input")
    assert os.path.isdir("output")


def test_get_env_variable_existing():
    # Set a temporary environment variable for testing
    os.environ["TEST_CREDENTIAL"] = "doisa782ubfdsa0q"
    val = get_env_variable("TEST_CREDENTIAL")
    assert val == "doisa782ubfdsa0q"


def test_get_env_variable_existing_unredacted():
    # Set a temporary environment variable for testing
    os.environ["TEST_CREDENTIAL"] = "doisa782ubfdsa0q"
    val = get_env_variable("TEST_CREDENTIAL", redact=False)
    assert val == "doisa782ubfdsa0q"


def test_get_env_variable_missing_required():
    from utils.file_ops import MissingEnvironmentVariable

    with pytest.raises(MissingEnvironmentVariable):
        get_env_variable("NON_EXISTENT_VAR", required=True)


def test_get_env_variable_missing_not_required():
    val = get_env_variable("NON_EXISTENT_VAR", required=False, default="default_val")
    assert val == "default_val"


def test_get_git_root():
    # Current directory is in a Git repository
    git_root = get_git_root()
    assert git_root is not None
    assert os.path.isdir(git_root)
    assert os.path.exists(os.path.join(git_root, ".git"))

    # Test with a non-existent path
    non_existent_path = "/path/to/non/existent/directory"
    git_root = get_git_root(non_existent_path)
    assert git_root is None
