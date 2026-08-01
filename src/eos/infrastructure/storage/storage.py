"""
EOS Storage Manager
~~~~~~~~~~~~~~~~~~~

Abstract interface for all storage implementations.

Concrete implementations:
    - FileStorage
    - JsonStorage
    - CloudStorage (future)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class StorageManager(ABC):
    """
    Base interface for all storage implementations.
    """

    @abstractmethod
    def exists(self, path: str | Path) -> bool:
        """
        Returns True if the file exists.
        """
        raise NotImplementedError

    @abstractmethod
    def create_directory(self, path: str | Path) -> None:
        """
        Creates a directory if it does not exist.
        """
        raise NotImplementedError

    @abstractmethod
    def delete(self, path: str | Path) -> None:
        """
        Deletes a file.
        """
        raise NotImplementedError

    @abstractmethod
    def copy(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:
        """
        Copies a file.
        """
        raise NotImplementedError

    @abstractmethod
    def move(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:
        """
        Moves a file.
        """
        raise NotImplementedError

    @abstractmethod
    def read_text(
        self,
        path: str | Path,
        encoding: str = "utf-8",
    ) -> str:
        """
        Reads a text file.
        """
        raise NotImplementedError

    @abstractmethod
    def write_text(
        self,
        path: str | Path,
        data: str,
        encoding: str = "utf-8",
    ) -> None:
        """
        Writes a text file.
        """
        raise NotImplementedError

    @abstractmethod
    def read_json(
        self,
        path: str | Path,
    ) -> dict[str, Any]:
        """
        Reads a JSON file.
        """
        raise NotImplementedError

    @abstractmethod
    def write_json(
        self,
        path: str | Path,
        data: dict[str, Any],
    ) -> None:
        """
        Writes a JSON file.
        """
        raise NotImplementedError
