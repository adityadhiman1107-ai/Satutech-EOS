"""
EOS JSON Storage
~~~~~~~~~~~~~~~~

JSON storage implementation.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .exceptions import FileNotFoundError, StorageReadError, StorageWriteError
from .file_storage import FileStorage
from .storage import StorageManager


class JsonStorage(StorageManager):
    """
    JSON storage implementation built on top of FileStorage.
    """

    def __init__(self) -> None:
        self._file_storage = FileStorage()

    # ---------------------------------------------------------
    # File Operations
    # ---------------------------------------------------------

    def exists(self, path: str | Path) -> bool:
        return self._file_storage.exists(path)

    def create_directory(self, path: str | Path) -> None:
        self._file_storage.create_directory(path)

    def delete(self, path: str | Path) -> None:
        self._file_storage.delete(path)

    def copy(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:
        self._file_storage.copy(source, destination)

    def move(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:
        self._file_storage.move(source, destination)

    def read_text(
        self,
        path: str | Path,
        encoding: str = "utf-8",
    ) -> str:
        return self._file_storage.read_text(path, encoding)

    def write_text(
        self,
        path: str | Path,
        data: str,
        encoding: str = "utf-8",
    ) -> None:
        self._file_storage.write_text(path, data, encoding)

    # ---------------------------------------------------------
    # JSON Operations
    # ---------------------------------------------------------

    def read_json(
        self,
        path: str | Path,
    ) -> dict[str, Any]:

        file = Path(path)

        if not file.exists():
            raise FileNotFoundError(f"{file} does not exist.")

        try:
            with file.open("r", encoding="utf-8") as f:
                return json.load(f)

        except json.JSONDecodeError as exc:
            raise StorageReadError(str(exc)) from exc

    def write_json(
        self,
        path: str | Path,
        data: dict[str, Any],
    ) -> None:

        file = Path(path)
        file.parent.mkdir(parents=True, exist_ok=True)

        try:
            with file.open("w", encoding="utf-8") as f:
                json.dump(
                    data,
                    f,
                    indent=4,
                    ensure_ascii=False,
                )

        except Exception as exc:
            raise StorageWriteError(str(exc)) from exc
