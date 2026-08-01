"""
EOS Database Connection
~~~~~~~~~~~~~~~~~~~~~~~

Thread-safe SQLite connection manager with context manager support.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from threading import Lock
from typing import Literal

from .exceptions import ConnectionError


class DatabaseConnection:
    """
    Thread-safe SQLite connection wrapper.

    Example:
        db = DatabaseConnection("data/eos.db")

        with db as conn:
            conn.execute("SELECT 1")
    """

    def __init__(self, database_path: str | Path) -> None:
        self._database_path = Path(database_path)
        self._database_path.parent.mkdir(parents=True, exist_ok=True)

        self._connection: sqlite3.Connection | None = None
        self._lock = Lock()

    @property
    def connection(self) -> sqlite3.Connection:
        """
        Returns an active SQLite connection.
        Creates one if necessary.
        """
        with self._lock:
            if self._connection is None:
                self._connect()

            if self._connection is None:
                raise ConnectionError("Failed to establish database connection.")

            return self._connection

    @property
    def is_connected(self) -> bool:
        """Returns True if a connection is active."""
        return self._connection is not None

    @property
    def database_path(self) -> Path:
        """Returns database file path."""
        return self._database_path

    def _connect(self) -> None:
        """
        Creates a SQLite connection.
        """
        try:
            self._connection = sqlite3.connect(
                self._database_path,
                check_same_thread=False,
            )
            self._connection.row_factory = sqlite3.Row

        except sqlite3.Error as exc:
            raise ConnectionError(str(exc)) from exc

    def cursor(self) -> sqlite3.Cursor:
        """
        Returns a database cursor.
        """
        return self.connection.cursor()

    def commit(self) -> None:
        """
        Commits the current transaction.
        """
        self.connection.commit()

    def rollback(self) -> None:
        """
        Rolls back the current transaction.
        """
        self.connection.rollback()

    def close(self) -> None:
        """
        Closes the database connection.
        """
        with self._lock:
            if self._connection is not None:
                self._connection.close()
                self._connection = None

    # ---------------------------------------------------------
    # Context Manager Support
    # ---------------------------------------------------------

    def __enter__(self) -> sqlite3.Connection:
        return self.connection

    def __exit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ) -> Literal[False]:
        if exc_type is None:
            self.commit()
        else:
            self.rollback()

        self.close()
        return False
