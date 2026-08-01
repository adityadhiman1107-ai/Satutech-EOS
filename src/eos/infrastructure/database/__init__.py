"""
EOS Database Infrastructure
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Public exports for the database infrastructure layer.
"""

from .connection import DatabaseConnection
from .database import DatabaseManager
from .exceptions import (
    ConnectionError,
    DatabaseClosedError,
    DatabaseError,
    QueryExecutionError,
    RecordNotFoundError,
    TransactionError,
)
from .sqlite_manager import SQLiteManager

__all__ = [
    "ConnectionError",
    "DatabaseClosedError",
    "DatabaseConnection",
    "DatabaseError",
    "DatabaseManager",
    "QueryExecutionError",
    "RecordNotFoundError",
    "SQLiteManager",
    "TransactionError",
]
