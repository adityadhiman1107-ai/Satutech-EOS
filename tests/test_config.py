import pytest

from eos.config.manager import ConfigManager
from eos.exceptions import ConfigurationError


def test_load_config(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
app:
  name: EOS
logging:
  level: INFO
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert config.get("app.name") == "EOS"
    assert config.get("logging.level") == "INFO"


def test_missing_config_file(tmp_path):
    config = ConfigManager(tmp_path / "missing.yaml")

    with pytest.raises(ConfigurationError):
        config.load()


def test_get_default_value(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
app:
  name: EOS
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert config.get("app.version", "1.0") == "1.0"


def test_nested_value(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
database:
  sqlite:
    path: data/eos.db
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert config.get("database.sqlite.path") == "data/eos.db"


def test_unknown_key_returns_none(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
app:
  name: EOS
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert config.get("unknown.key") is None


def test_config_property(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
app:
  name: EOS
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert isinstance(config.config, dict)
    assert config.config["app"]["name"] == "EOS"


def test_empty_yaml(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text("", encoding="utf-8")

    config = ConfigManager(config_file)
    config.load()

    assert config.config == {}


def test_multiple_reads(tmp_path):
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
logging:
  level: DEBUG
""",
        encoding="utf-8",
    )

    config = ConfigManager(config_file)
    config.load()

    assert config.get("logging.level") == "DEBUG"
    assert config.get("logging.level") == "DEBUG"
