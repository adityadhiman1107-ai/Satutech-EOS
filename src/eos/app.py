"""
EOS Application
"""

from .bootstrap import bootstrap
from .utils.logger import LoggerManager


class EOSApplication:
    """Main EOS application."""

    def __init__(self):
        self.config = None
        self.logger = LoggerManager.get_logger(__name__)

    def start(self):
        """Start the application."""

        self.config = bootstrap()
        self.logger.info("EOS Application Started")

    def stop(self):
        """Shutdown the application."""

        self.logger.info("EOS Application Stopped")
