"""
EOS Scheduler Trigger
~~~~~~~~~~~~~~~~~~~~~

Defines when a scheduled job should execute.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import UTC, datetime, timedelta


class Trigger(ABC):
    """
    Base class for all scheduler triggers.
    """

    @abstractmethod
    def next_run(
        self,
        after: datetime,
    ) -> datetime:
        """
        Return the next execution time.
        """
        raise NotImplementedError


class IntervalTrigger(Trigger):
    """
    Executes a job at a fixed interval.
    """

    def __init__(
        self,
        interval: timedelta,
    ) -> None:
        if interval <= timedelta():
            raise ValueError("Interval must be greater than zero.")

        self._interval = interval

    @property
    def interval(self) -> timedelta:
        """
        Trigger interval.
        """
        return self._interval

    def next_run(
        self,
        after: datetime,
    ) -> datetime:
        """
        Compute the next execution time.
        """
        return after + self._interval


class OneShotTrigger(Trigger):
    """
    Executes a job only once.
    """

    def __init__(
        self,
        run_at: datetime,
    ) -> None:
        self._run_at = run_at.astimezone(UTC)

    @property
    def run_at(self) -> datetime:
        """
        Scheduled execution time.
        """
        return self._run_at

    def next_run(
        self,
        after: datetime,
    ) -> datetime:
        """
        Return the scheduled execution time.
        """
        return self._run_at
