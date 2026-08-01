"""
EOS Scheduler Job
~~~~~~~~~~~~~~~~~

Represents a schedulable unit of work.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from .policy import RetryPolicy
from .trigger import Trigger


class Job:
    """
    Represents a scheduled job.
    """

    def __init__(
        self,
        name: str,
        callback: Callable[..., Any],
        *,
        trigger: Trigger,
        retry_policy: RetryPolicy | None = None,
        priority: int = 0,
    ) -> None:
        self._id = str(uuid4())

        self._name = name
        self._callback = callback

        self._trigger = trigger

        self._retry_policy = retry_policy if retry_policy is not None else RetryPolicy()

        self._priority = priority

        self._created_at = datetime.now(UTC)

        self._execution_count = 0
        self._last_run: datetime | None = None

        self._enabled = True

    # ---------------------------------------------------------
    # Properties
    # ---------------------------------------------------------

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def callback(self) -> Callable[..., Any]:
        return self._callback

    @property
    def trigger(self) -> Trigger:
        return self._trigger

    @property
    def retry_policy(self) -> RetryPolicy:
        return self._retry_policy

    @property
    def priority(self) -> int:
        return self._priority

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def execution_count(self) -> int:
        return self._execution_count

    @property
    def last_run(self) -> datetime | None:
        return self._last_run

    @property
    def enabled(self) -> bool:
        return self._enabled

    # ---------------------------------------------------------
    # State
    # ---------------------------------------------------------

    def enable(self) -> None:
        self._enabled = True

    def disable(self) -> None:
        self._enabled = False

    # ---------------------------------------------------------
    # Execution
    # ---------------------------------------------------------

    def execute(self) -> Any:
        """
        Execute the job callback.
        """
        result = self._callback()

        self._execution_count += 1
        self._last_run = datetime.now(UTC)

        return result

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"id='{self._id}', "
            f"name='{self._name}', "
            f"priority={self._priority})"
        )
