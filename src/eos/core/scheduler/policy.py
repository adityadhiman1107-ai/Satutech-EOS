"""
EOS Scheduler Retry Policy
~~~~~~~~~~~~~~~~~~~~~~~~~~

Defines retry behavior for scheduled jobs.
"""

from __future__ import annotations

from datetime import timedelta


class RetryPolicy:
    """
    Defines how a job should be retried after failure.
    """

    def __init__(
        self,
        max_retries: int = 0,
        retry_delay: timedelta = timedelta(),
    ) -> None:
        if max_retries < 0:
            raise ValueError("max_retries cannot be negative.")

        if retry_delay < timedelta():
            raise ValueError("retry_delay cannot be negative.")

        self._max_retries = max_retries
        self._retry_delay = retry_delay

    @property
    def max_retries(self) -> int:
        """
        Maximum retry attempts.
        """
        return self._max_retries

    @property
    def retry_delay(self) -> timedelta:
        """
        Delay before the next retry.
        """
        return self._retry_delay

    def can_retry(
        self,
        attempts: int,
    ) -> bool:
        """
        Returns True if another retry is allowed.
        """
        return attempts < self._max_retries

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"max_retries={self._max_retries}, "
            f"retry_delay={self._retry_delay})"
        )
