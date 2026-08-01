"""
EOS Bootstrap

Initializes the EOS application.
"""

from .config.manager import ConfigManager
from .constants import (
    APP_ENV,
    APP_NAME,
    APP_VERSION,
    ASSETS_DIR,
    CONFIG_DIR,
    DATA_DIR,
    DEFAULT_CONFIG_FILE,
    LOG_DIR,
    LOG_FILE,
)
from .utils.logger import LoggerManager


def _create_directories() -> None:
    """Create required project directories."""

    for directory in (
        LOG_DIR,
        DATA_DIR,
        CONFIG_DIR,
        ASSETS_DIR,
    ):
        directory.mkdir(parents=True, exist_ok=True)


def bootstrap() -> ConfigManager:
    """
    Initialize EOS.

    Returns:
        ConfigManager
    """

    # Create required folders
    _create_directories()

    # Load configuration
    config = ConfigManager(DEFAULT_CONFIG_FILE)
    config.load()

    # Initialize logger
    LoggerManager.initialize(
        LOG_FILE,
        config.get("logging", {}).get("level", "INFO"),
    )

    logger = LoggerManager.get_logger(__name__)

    logger.info("=" * 50)
    logger.info("%s v%s", APP_NAME, APP_VERSION)
    logger.info("Environment : %s", APP_ENV)
    logger.info("Configuration Loaded")
    logger.info("Bootstrap completed successfully")

    return config
