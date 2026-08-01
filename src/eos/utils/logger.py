"""
EOS Logger
"""

import logging
from pathlib import Path


class LoggerManager:
    """Centralized logger configuration."""

    @staticmethod
    def initialize(log_file: Path, level: str = "INFO") -> None:
        """Initialize application logging."""

        logging.basicConfig(
            level=getattr(logging, level.upper(), logging.INFO),
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            handlers=[
                logging.FileHandler(log_file, encoding="utf-8"),
                logging.StreamHandler(),
            ],
            force=True,  # Reconfigure logging if already initialized
        )

    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        """Return a configured logger."""

        return logging.getLogger(name)
