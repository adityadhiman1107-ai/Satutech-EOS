"""
EOS File Storage
~~~~~~~~~~~~~~~~

Concrete implementation of the StorageManager interface
for file operations.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from .exceptions import (
    FileNotFoundError,
    StoragePermissionError,
    StorageReadError,
    StorageWriteError,
)


class FileStorage:
    """
    Production-ready file storage implementation.
    """

    def exists(self, path: str | Path) -> bool:
        return Path(path).exists()

    def create_directory(self, path: str | Path) -> None:
        Path(path).mkdir(parents=True, exist_ok=True)

    def delete(self, path: str | Path) -> None:
        file = Path(path)

        if not file.exists():
            raise FileNotFoundError(f"{file} does not exist.")

        try:
            file.unlink()

        except PermissionError as exc:
            raise StoragePermissionError(str(exc)) from exc

    def copy(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:

        src = Path(source)
        dst = Path(destination)

        if not src.exists():
            raise FileNotFoundError(f"{src} does not exist.")

        dst.parent.mkdir(parents=True, exist_ok=True)

        try:
            shutil.copy2(src, dst)

        except PermissionError as exc:
            raise StoragePermissionError(str(exc)) from exc

    def move(
        self,
        source: str | Path,
        destination: str | Path,
    ) -> None:

        src = Path(source)
        dst = Path(destination)

        if not src.exists():
            raise FileNotFoundError(f"{src} does not exist.")

        dst.parent.mkdir(parents=True, exist_ok=True)

        try:
            shutil.move(str(src), str(dst))

        except PermissionError as exc:
            raise StoragePermissionError(str(exc)) from exc

    def read_text(
        self,
        path: str | Path,
        encoding: str = "utf-8",
    ) -> str:

        file = Path(path)

        if not file.exists():
            raise FileNotFoundError(f"{file} does not exist.")

        try:
            return file.read_text(encoding=encoding)

        except PermissionError as exc:
            raise StoragePermissionError(str(exc)) from exc

        except Exception as exc:
            raise StorageReadError(str(exc)) from exc

    def write_text(
        self,
        path: str | Path,
        data: str,
        encoding: str = "utf-8",
    ) -> None:

        file = Path(path)

        file.parent.mkdir(parents=True, exist_ok=True)

        try:
            file.write_text(data, encoding=encoding)

        except PermissionError as exc:
            raise StoragePermissionError(str(exc)) from exc

        except Exception as exc:
            raise StorageWriteError(str(exc)) from exc
