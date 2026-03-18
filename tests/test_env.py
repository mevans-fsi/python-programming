import logging
import os

from utils.file_ops import get_env_variable, get_git_root
from utils.logger_setup import setup_universal_logging

if __name__ == "__main__":
    setup_universal_logging(default_level=logging.DEBUG)
    logger = logging.getLogger(__name__)

    TEST_CREDENTIAL = get_env_variable("TEST_CREDENTIAL")
    print(f"{TEST_CREDENTIAL = }")

    git_root_path = get_git_root()
    print(f"{git_root_path = }")

    logger.info("%s complete.", os.path.basename(__file__))
