"""
EOS TTL Cache
~~~~~~~~~~~~~

Thread-safe cache with Time-To-Live (TTL) support.
"""

from __future__ import annotations

import time
from threading import RLock
from typing import Any

from .memory_cache import MemoryCache


class TTLCache(MemoryCache):
    """
    In-memory cache with expiration support.
    """

    def __init__(self) -> None:
        super().__init__()
        self._expiry: dict[str, float] = {}
        self._lock = RLock()

    def set(
        self,
        key: str,
        value: Any,
        ttl: float | None = None,
    ) -> None:
        with self._lock:
            super().set(key, value)

            if ttl is None:
                self._expiry.pop(key, None)
            else:
                self._expiry[key] = time.time() + ttl

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        with self._lock:
            if key in self._expiry and time.time() >= self._expiry[key]:
                super().remove(key)
                self._expiry.pop(key, None)

            return super().get(key, default)

    def remove(
        self,
        key: str,
    ) -> None:
        with self._lock:
            super().remove(key)
            self._expiry.pop(key, None)

    def clear(self) -> None:
        with self._lock:
            super().clear()
            self._expiry.clear()

    def cleanup(self) -> None:
        """
        Remove all expired cache entries.
        """

        with self._lock:

            expired = [
                key for key, expiry in self._expiry.items() if time.time() >= expiry
            ]

            for key in expired:
                super().remove(key)
                self._expiry.pop(key, None)
