"""
EOS Cache Manager
~~~~~~~~~~~~~~~~~

Abstract interface for all cache implementations.

Concrete implementations:
    - MemoryCache
    - TTLCache
    - RedisCache (future)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class CacheManager(ABC):
    """
    Base interface for all cache implementations.
    """

    @abstractmethod
    def set(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Store a value in the cache.
        """
        raise NotImplementedError

    @abstractmethod
    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """
        Retrieve a value from the cache.
        """
        raise NotImplementedError

    @abstractmethod
    def remove(
        self,
        key: str,
    ) -> None:
        """
        Remove a value from the cache.
        """
        raise NotImplementedError

    @abstractmethod
    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Returns True if the key exists.
        """
        raise NotImplementedError

    @abstractmethod
    def clear(self) -> None:
        """
        Remove all cache entries.
        """
        raise NotImplementedError

    @abstractmethod
    def size(self) -> int:
        """
        Returns the number of cached items.
        """
        raise NotImplementedError
