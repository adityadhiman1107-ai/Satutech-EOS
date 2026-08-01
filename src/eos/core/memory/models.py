"""
EOS Memory Models
~~~~~~~~~~~~~~~~~

Immutable data models used by the EOS memory system.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4


@dataclass(slots=True, frozen=True)
class MemoryRecord:
    """
    Immutable representation of a memory.
    """

    id: str = field(default_factory=lambda: str(uuid4()))

    key: str = ""

    value: Any = None

    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    tags: tuple[str, ...] = field(
        default_factory=tuple,
    )

    metadata: dict[str, Any] = field(
        default_factory=dict,
    )

    def __post_init__(self) -> None:
        if not self.key.strip():
            raise ValueError("Memory key cannot be empty.")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(" f"id='{self.id}', " f"key='{self.key}')"
