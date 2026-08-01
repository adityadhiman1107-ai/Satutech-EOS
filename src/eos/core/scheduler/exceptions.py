"""
EOS Scheduler Exceptions
~~~~~~~~~~~~~~~~~~~~~~~~

Exceptions used by the EOS scheduler.
"""

from __future__ import annotations


class SchedulerError(Exception):
    """
    Base exception for all scheduler-related errors.
    """


class JobAlreadyRegisteredError(SchedulerError):
    """
    Raised when a job is registered more than once.
    """


class JobNotFoundError(SchedulerError):
    """
    Raised when a requested job does not exist.
    """


class SchedulerRunningError(SchedulerError):
    """
    Raised when an operation requires the scheduler
    to be stopped.
    """


class SchedulerStoppedError(SchedulerError):
    """
    Raised when an operation requires the scheduler
    to be running.
    """


class JobExecutionError(SchedulerError):
    """
    Raised when a scheduled job fails.
    """


class RetryLimitExceededError(SchedulerError):
    """
    Raised when a job exceeds its retry limit.
    """
