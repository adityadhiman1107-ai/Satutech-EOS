"""
EOS Memory Cache
~~~~~~~~~~~~~~~~

Thread-safe in-memory cache implementation.
"""

from __future__ import annotations

from threading import RLock
from typing import Any

from .cache import CacheManager


class MemoryCache(CacheManager):
    """
    Thread-safe in-memory cache.
    """

    def __init__(self) -> None:
        self._cache: dict[str, Any] = {}
        self._lock = RLock()

    # ---------------------------------------------------------
    # Cache Operations
    # ---------------------------------------------------------

    def set(
        self,
        key: str,
        value: Any,
    ) -> None:
        with self._lock:
            self._cache[key] = value

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        with self._lock:
            return self._cache.get(key, default)

    def remove(
        self,
        key: str,
    ) -> None:
        with self._lock:
            self._cache.pop(key, None)

    def exists(
        self,
        key: str,
    ) -> bool:
        with self._lock:
            return key in self._cache

    def clear(self) -> None:
        with self._lock:
            self._cache.clear()

    def size(self) -> int:
        with self._lock:
            return len(self._cache)

    # ---------------------------------------------------------
    # Python Helpers
    # ---------------------------------------------------------

    def __contains__(self, key: str) -> bool:
        return self.exists(key)

    def __len__(self) -> int:
        return self.size()

    def __getitem__(self, key: str) -> Any:
        return self._cache[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.set(key, value)

    def __delitem__(self, key: str) -> None:
        self.remove(key)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(size={self.size()})"
