"""
EOS Memory Store
~~~~~~~~~~~~~~~~

Defines the storage interface for the EOS memory system.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .memory import Memory


class MemoryStore(ABC):
    """
    Abstract storage backend for EOS memories.
    """

    @abstractmethod
    def save(
        self,
        memory: Memory,
    ) -> None:
        """
        Store a memory.
        """
        raise NotImplementedError

    @abstractmethod
    def get(
        self,
        key: str,
    ) -> Memory:
        """
        Retrieve a memory by key.
        """
        raise NotImplementedError

    @abstractmethod
    def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a memory.
        """
        raise NotImplementedError

    @abstractmethod
    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Returns True if the memory exists.
        """
        raise NotImplementedError

    @abstractmethod
    def all(
        self,
    ) -> tuple[Memory, ...]:
        """
        Return all stored memories.
        """
        raise NotImplementedError

    @abstractmethod
    def clear(
        self,
    ) -> None:
        """
        Remove all memories.
        """
        raise NotImplementedError

    @abstractmethod
    def count(
        self,
    ) -> int:
        """
        Return the number of stored memories.
        """
        raise NotImplementedError
