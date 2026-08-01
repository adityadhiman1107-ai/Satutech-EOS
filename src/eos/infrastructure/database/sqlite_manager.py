"""
EOS SQLite Manager
~~~~~~~~~~~~~~~~~~

Concrete SQLite implementation of the DatabaseManager interface.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any, Literal, Self

from .connection import DatabaseConnection
from .database import DatabaseManager
from .exceptions import QueryExecutionError, TransactionError


class SQLiteManager(DatabaseManager):
    """
    SQLite implementation of the DatabaseManager interface.
    """

    def __init__(self, database_path: str | Path) -> None:
        self._connection = DatabaseConnection(database_path)
        _ = self._connection.connection

    # ---------------------------------------------------------
    # Connection
    # ---------------------------------------------------------

    @property
    def is_connected(self) -> bool:
        return self._connection.is_connected

    def connect(self) -> None:
        _ = self._connection.connection

    def disconnect(self) -> None:
        self._connection.close()

    # ---------------------------------------------------------
    # SQL Execution
    # ---------------------------------------------------------

    def execute(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> None:
        try:
            cursor = self._connection.cursor()
            cursor.execute(query, parameters or ())
            self._connection.commit()

        except sqlite3.Error as exc:
            self._connection.rollback()
            raise QueryExecutionError(str(exc)) from exc

    def executemany(
        self,
        query: str,
        parameter_sets: Iterable[Sequence[Any]],
    ) -> None:
        try:
            cursor = self._connection.cursor()
            cursor.executemany(query, parameter_sets)
            self._connection.commit()

        except sqlite3.Error as exc:
            self._connection.rollback()
            raise QueryExecutionError(str(exc)) from exc

    # ---------------------------------------------------------
    # Queries
    # ---------------------------------------------------------

    def fetch_one(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> dict[str, Any] | None:

        try:
            cursor = self._connection.cursor()
            cursor.execute(query, parameters or ())
            row = cursor.fetchone()

            return dict(row) if row else None

        except sqlite3.Error as exc:
            raise QueryExecutionError(str(exc)) from exc

    def fetch_all(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> list[dict[str, Any]]:

        try:
            cursor = self._connection.cursor()
            cursor.execute(query, parameters or ())
            rows = cursor.fetchall()

            return [dict(row) for row in rows]

        except sqlite3.Error as exc:
            raise QueryExecutionError(str(exc)) from exc

    # ---------------------------------------------------------
    # Transactions
    # ---------------------------------------------------------

    def begin(self) -> None:
        try:
            self._connection.cursor().execute("BEGIN")

        except sqlite3.Error as exc:
            raise TransactionError(str(exc)) from exc

    def commit(self) -> None:
        try:
            self._connection.commit()

        except sqlite3.Error as exc:
            raise TransactionError(str(exc)) from exc

    def rollback(self) -> None:
        try:
            self._connection.rollback()

        except sqlite3.Error as exc:
            raise TransactionError(str(exc)) from exc

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def table_exists(self, table_name: str) -> bool:

        query = """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        AND name=?;
        """

        return self.fetch_one(query, (table_name,)) is not None

    def create_database(self) -> None:
        """
        Ensures the database file exists.
        """
        self.connect()

    # ---------------------------------------------------------
    # Context Manager
    # ---------------------------------------------------------

    def __enter__(self) -> Self:
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> Literal[False]:

        if exc_type is None:
            self.commit()
        else:
            self.rollback()

        self.disconnect()

        return False
