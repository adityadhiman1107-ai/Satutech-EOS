"""
EOS Memory Retrieval
~~~~~~~~~~~~~~~~~~~~

Provides memory retrieval strategies.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .memory import Memory


class MemoryRetrievalStrategy(ABC):
    """
    Base class for all memory retrieval strategies.
    """

    @abstractmethod
    def retrieve(
        self,
        memories: tuple[Memory, ...],
        query: str,
    ) -> tuple[Memory, ...]:
        """
        Retrieve matching memories.
        """
        raise NotImplementedError


class ExactMatchRetrieval(MemoryRetrievalStrategy):
    """
    Retrieves memories whose key exactly matches the query.
    """

    def retrieve(
        self,
        memories: tuple[Memory, ...],
        query: str,
    ) -> tuple[Memory, ...]:
        return tuple(memory for memory in memories if memory.key == query)


class TagRetrieval(MemoryRetrievalStrategy):
    """
    Retrieves memories containing a given tag.
    """

    def retrieve(
        self,
        memories: tuple[Memory, ...],
        query: str,
    ) -> tuple[Memory, ...]:
        return tuple(memory for memory in memories if memory.has_tag(query))
