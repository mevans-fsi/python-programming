import logging
import sys
from logging.handlers import RotatingFileHandler

# Try to import colorlog, fall back to plain text if not installed
try:
    from colorlog import ColoredFormatter

    COLOR_AVAILABLE = True
except ImportError:
    COLOR_AVAILABLE = False


def setup_universal_logging(default_level=logging.INFO, log_file="app.log"):
    """
    Sets up a global logging configuration for the entire project.
    Includes colorized console output and plain text file output.
    """
    # 1. Create the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(default_level)

    # Clean up any existing handlers (prevents double-logging if called twice)
    if root_logger.hasHandlers():
        root_logger.handlers.clear()

    # 2. Define Formats
    # Console format: Level [Module Name] Message
    if COLOR_AVAILABLE:
        console_format = "%(log_color)s%(levelname)-8s %(cyan)s[%(name)s]%(reset)s %(blue)s%(message)s"
        console_formatter = ColoredFormatter(
            console_format,
            log_colors={
                "DEBUG": "white",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "bold_red",
            },
        )
    else:
        # Fallback format if colorlog is missing
        console_format = "%(levelname)-8s [%(name)s] %(message)s"
        console_formatter = logging.Formatter(console_format)

    # File format: Standard ISO timestamp and detailed info
    file_format = (
        "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
    )
    file_formatter = logging.Formatter(file_format)

    # 3. Create Handlers
    # Console (stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(console_formatter)

    # File (Rotating to save space)
    file_handler = RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=2
    )
    file_handler.setFormatter(file_formatter)

    # 4. Add handlers to root logger
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    logging.debug("Universal logging initialized.")
