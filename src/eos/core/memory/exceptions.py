"""
EOS Memory Exceptions
~~~~~~~~~~~~~~~~~~~~~

Exceptions used by the EOS memory subsystem.
"""

from __future__ import annotations


class MemoryError(Exception):
    """
    Base exception for all memory-related errors.
    """


class MemoryNotFoundError(MemoryError):
    """
    Raised when a requested memory does not exist.
    """


class MemoryAlreadyExistsError(MemoryError):
    """
    Raised when attempting to store a duplicate memory.
    """


class MemoryStorageError(MemoryError):
    """
    Raised when a memory cannot be stored.
    """


class MemoryRetrievalError(MemoryError):
    """
    Raised when memory retrieval fails.
    """


class MemoryValidationError(MemoryError):
    """
    Raised when memory validation fails.
    """


class MemoryCapacityExceededError(MemoryError):
    """
    Raised when the configured memory capacity is exceeded.
    """
