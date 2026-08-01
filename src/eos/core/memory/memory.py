"""
EOS Memory
~~~~~~~~~~

Runtime memory object.
"""

from __future__ import annotations

from .models import MemoryRecord


class Memory:
    """
    Runtime representation of a memory.
    """

    def __init__(
        self,
        record: MemoryRecord,
    ) -> None:
        self._record = record

    # ---------------------------------------------------------
    # Properties
    # ---------------------------------------------------------

    @property
    def record(self) -> MemoryRecord:
        """
        Underlying immutable memory record.
        """
        return self._record

    @property
    def id(self) -> str:
        return self._record.id

    @property
    def key(self) -> str:
        return self._record.key

    @property
    def value(self):
        return self._record.value

    @property
    def tags(self) -> tuple[str, ...]:
        return self._record.tags

    @property
    def metadata(self) -> dict[str, object]:
        return self._record.metadata

    @property
    def created_at(self):
        return self._record.created_at

    @property
    def updated_at(self):
        return self._record.updated_at

    # ---------------------------------------------------------
    # Queries
    # ---------------------------------------------------------

    def has_tag(
        self,
        tag: str,
    ) -> bool:
        """
        Returns True if the memory contains the tag.
        """
        return tag in self._record.tags

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(" f"id='{self.id}', " f"key='{self.key}')"
