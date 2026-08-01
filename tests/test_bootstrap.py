from eos.bootstrap import bootstrap
from eos.config.manager import ConfigManager


def test_bootstrap_returns_config():
    config = bootstrap()

    assert isinstance(config, ConfigManager)


def test_bootstrap_config_loaded():
    config = bootstrap()

    assert config.config is not None
