"""
EOS Database Manager
~~~~~~~~~~~~~~~~~~~~

Abstract interface for all database implementations.

Concrete implementations:
    - SQLiteManager
    - PostgreSQLManager (future)
    - MySQLManager (future)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Sequence
from typing import Any


class DatabaseManager(ABC):
    """
    Base interface for all database managers.
    """

    @abstractmethod
    def connect(self) -> None:
        """
        Establish a database connection.
        """
        raise NotImplementedError

    @abstractmethod
    def disconnect(self) -> None:
        """
        Close the database connection.
        """
        raise NotImplementedError

    @abstractmethod
    def execute(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> None:
        """
        Execute a SQL statement.
        """
        raise NotImplementedError

    @abstractmethod
    def executemany(
        self,
        query: str,
        parameter_sets: Iterable[Sequence[Any]],
    ) -> None:
        """
        Execute a SQL statement multiple times.
        """
        raise NotImplementedError

    @abstractmethod
    def fetch_one(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> dict[str, Any] | None:
        """
        Execute a query and return a single record.

        Returns:
            dict | None
        """
        raise NotImplementedError

    @abstractmethod
    def fetch_all(
        self,
        query: str,
        parameters: Sequence[Any] | None = None,
    ) -> list[dict[str, Any]]:
        """
        Execute a query and return all matching records.

        Returns:
            List[dict]
        """
        raise NotImplementedError

    @abstractmethod
    def begin(self) -> None:
        """
        Begin a transaction.
        """
        raise NotImplementedError

    @abstractmethod
    def commit(self) -> None:
        """
        Commit the current transaction.
        """
        raise NotImplementedError

    @abstractmethod
    def rollback(self) -> None:
        """
        Roll back the current transaction.
        """
        raise NotImplementedError

    @abstractmethod
    def table_exists(self, table_name: str) -> bool:
        """
        Check whether a table exists.
        """
        raise NotImplementedError

    @property
    @abstractmethod
    def is_connected(self) -> bool:
        """
        Returns True if the database connection is active.
        """
        raise NotImplementedError
