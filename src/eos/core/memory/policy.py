"""
EOS Memory Policy
~~~~~~~~~~~~~~~~~

Defines retention rules for EOS memories.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from .memory import Memory


class MemoryPolicy:
    """
    Defines memory retention behavior.
    """

    def __init__(
        self,
        *,
        max_memories: int = 10_000,
        ttl: timedelta | None = None,
    ) -> None:
        if max_memories <= 0:
            raise ValueError("max_memories must be greater than zero.")

        if ttl is not None and ttl <= timedelta():
            raise ValueError("ttl must be greater than zero.")

        self._max_memories = max_memories
        self._ttl = ttl

    @property
    def max_memories(self) -> int:
        """
        Maximum allowed memories.
        """
        return self._max_memories

    @property
    def ttl(self) -> timedelta | None:
        """
        Memory time-to-live.
        """
        return self._ttl

    def is_expired(
        self,
        memory: Memory,
        *,
        now: datetime | None = None,
    ) -> bool:
        """
        Returns True if the memory has expired.
        """
        if self._ttl is None:
            return False

        current_time = now or datetime.now(UTC)

        return (current_time - memory.created_at) >= self._ttl

    def can_store(
        self,
        current_count: int,
    ) -> bool:
        """
        Returns True if another memory may be stored.
        """
        return current_count < self._max_memories

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"max_memories={self._max_memories}, "
            f"ttl={self._ttl})"
        )
