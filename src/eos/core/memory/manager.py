"""
EOS Memory Manager
~~~~~~~~~~~~~~~~~~

Coordinates memory storage, retrieval,
and retention policies.
"""

from __future__ import annotations

from .exceptions import (
    MemoryAlreadyExistsError,
    MemoryCapacityExceededError,
    MemoryNotFoundError,
)
from .memory import Memory
from .policy import MemoryPolicy
from .retrieval import MemoryRetrievalStrategy
from .store import MemoryStore


class MemoryManager:
    """
    Coordinates the EOS memory system.
    """

    def __init__(
        self,
        store: MemoryStore,
        retrieval: MemoryRetrievalStrategy,
        policy: MemoryPolicy | None = None,
    ) -> None:
        self._store = store
        self._retrieval = retrieval
        self._policy = policy or MemoryPolicy()

    # ---------------------------------------------------------
    # Storage
    # ---------------------------------------------------------

    def save(
        self,
        memory: Memory,
    ) -> None:
        """
        Store a memory.
        """
        if self._store.exists(memory.key):
            raise MemoryAlreadyExistsError(f"Memory '{memory.key}' already exists.")

        if not self._policy.can_store(self._store.count()):
            raise MemoryCapacityExceededError("Memory capacity exceeded.")

        self._store.save(memory)

    def get(
        self,
        key: str,
    ) -> Memory:
        """
        Return a memory by key.
        """
        if not self._store.exists(key):
            raise MemoryNotFoundError(f"Memory '{key}' was not found.")

        return self._store.get(key)

    def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a memory.
        """
        if not self._store.exists(key):
            raise MemoryNotFoundError(f"Memory '{key}' was not found.")

        self._store.delete(key)

    # ---------------------------------------------------------
    # Retrieval
    # ---------------------------------------------------------

    def search(
        self,
        query: str,
    ) -> tuple[Memory, ...]:
        """
        Search memories.
        """
        return self._retrieval.retrieve(
            self._store.all(),
            query,
        )

    # ---------------------------------------------------------
    # Queries
    # ---------------------------------------------------------

    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Returns True if a memory exists.
        """
        return self._store.exists(key)

    def count(self) -> int:
        """
        Returns the number of stored memories.
        """
        return self._store.count()

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def clear(self) -> None:
        """
        Remove every memory.
        """
        self._store.clear()
