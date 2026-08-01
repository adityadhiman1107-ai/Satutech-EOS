"""
EOS Configuration Manager
"""

from pathlib import Path

import yaml

from ..exceptions import ConfigurationError


class ConfigManager:
    """Loads and provides application configuration."""

    def __init__(self, config_file: Path):
        self._config_file = config_file
        self._config: dict = {}

    def load(self) -> None:
        """Load configuration from YAML."""

        if not self._config_file.exists():
            raise ConfigurationError(
                f"Configuration file not found: {self._config_file}"
            )

        with self._config_file.open("r", encoding="utf-8") as file:
            self._config = yaml.safe_load(file) or {}

    def get(self, key: str, default=None):
        """
        Get a configuration value using dot notation.

        Example:
            config.get("logging.level")
        """

        value = self._config

        for part in key.split("."):
            if isinstance(value, dict) and part in value:
                value = value[part]
            else:
                return default

        return value

    @property
    def config(self) -> dict:
        """Return the complete configuration."""

        return self._config
