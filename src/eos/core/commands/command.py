"""
EOS Command
~~~~~~~~~~~

Base immutable command for the EOS command system.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class Command:
    """
    Base class for all EOS commands.

    Every command represents a single action
    that should be executed by exactly one handler.
    """

    name: str
    payload: dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(UTC))
