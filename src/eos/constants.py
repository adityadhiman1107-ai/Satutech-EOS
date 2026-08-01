"""
EOS Global Constants

This module contains application-wide constants used across the project.
"""

from pathlib import Path

# ==========================================================
# Application Information
# ==========================================================

APP_NAME = "EOS"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Satutech"
APP_ENV = "development"

# ==========================================================
# Project Paths
# ==========================================================

ROOT_DIR = Path(__file__).resolve().parents[2]

SRC_DIR = ROOT_DIR / "src"
CONFIG_DIR = ROOT_DIR / "configs"
DATA_DIR = ROOT_DIR / "data"
LOG_DIR = ROOT_DIR / "logs"
ASSETS_DIR = ROOT_DIR / "assets"
TESTS_DIR = ROOT_DIR / "tests"

# ==========================================================
# Configuration
# ==========================================================

DEFAULT_CONFIG_FILE = CONFIG_DIR / "development.yaml"

# ==========================================================
# Logging
# ==========================================================

LOG_FILE = LOG_DIR / "eos.log"
LOG_LEVEL = "INFO"

# ==========================================================
# Exit Codes
# ==========================================================

EXIT_SUCCESS = 0
EXIT_FAILURE = 1
