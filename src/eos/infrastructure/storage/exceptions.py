"""
EOS Storage Exceptions
~~~~~~~~~~~~~~~~~~~~~~

Custom exceptions used by the Storage Infrastructure layer.
"""

from __future__ import annotations


class StorageError(Exception):
    """
    Base exception for all storage-related errors.
    """


class FileNotFoundError(StorageError):
    """
    Raised when a file does not exist.
    """


class FileAlreadyExistsError(StorageError):
    """
    Raised when a file already exists.
    """


class InvalidPathError(StorageError):
    """
    Raised when a path is invalid.
    """


class StoragePermissionError(StorageError):
    """
    Raised when access to a file or directory is denied.
    """


class StorageReadError(StorageError):
    """
    Raised when reading from storage fails.
    """


class StorageWriteError(StorageError):
    """
    Raised when writing to storage fails.
    """
