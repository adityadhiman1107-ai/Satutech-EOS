"""
EOS Scheduler
~~~~~~~~~~~~~

Coordinates scheduled job execution.
"""

from __future__ import annotations

from threading import RLock

from .exceptions import (
    JobAlreadyRegisteredError,
    JobExecutionError,
    JobNotFoundError,
    SchedulerRunningError,
    SchedulerStoppedError,
)
from .job import Job
from .queue import JobQueue


class Scheduler:
    """
    Thread-safe in-memory scheduler.
    """

    def __init__(self) -> None:
        self._jobs: dict[str, Job] = {}
        self._queue = JobQueue()

        self._running = False

        self._lock = RLock()

    # ---------------------------------------------------------
    # Lifecycle
    # ---------------------------------------------------------

    def start(self) -> None:
        """
        Start the scheduler.
        """
        with self._lock:
            if self._running:
                raise SchedulerRunningError("Scheduler is already running.")

            self._running = True

    def stop(self) -> None:
        """
        Stop the scheduler.
        """
        with self._lock:
            if not self._running:
                raise SchedulerStoppedError("Scheduler is already stopped.")

            self._running = False

    @property
    def is_running(self) -> bool:
        """
        Returns True if scheduler is running.
        """
        return self._running

    # ---------------------------------------------------------
    # Jobs
    # ---------------------------------------------------------

    def register(
        self,
        job: Job,
        priority: int = 0,
    ) -> None:
        """
        Register a job.
        """
        with self._lock:
            if job.id in self._jobs:
                raise JobAlreadyRegisteredError(
                    f"Job '{job.name}' is already registered."
                )

            self._jobs[job.id] = job

            self._queue.push(
                job,
                priority,
            )

    def unregister(
        self,
        job_id: str,
    ) -> None:
        """
        Remove a registered job.
        """
        with self._lock:
            if job_id not in self._jobs:
                raise JobNotFoundError(f"Unknown job '{job_id}'.")

            del self._jobs[job_id]

    def has_job(
        self,
        job_id: str,
    ) -> bool:
        """
        Returns True if a job exists.
        """
        with self._lock:
            return job_id in self._jobs

    def job_count(self) -> int:
        """
        Number of registered jobs.
        """
        with self._lock:
            return len(self._jobs)

    # ---------------------------------------------------------
    # Execution
    # ---------------------------------------------------------

    def run_next(self) -> None:
        """
        Execute the next queued job.
        """
        with self._lock:
            if not self._running:
                raise SchedulerStoppedError("Scheduler is not running.")

            if self._queue.is_empty():
                return

            job = self._queue.pop()

        try:
            job.execute()

        except Exception as exc:
            raise JobExecutionError(f"Job '{job.name}' failed.") from exc

    # ---------------------------------------------------------
    # Utilities
    # ---------------------------------------------------------

    def clear(self) -> None:
        """
        Remove all jobs.
        """
        with self._lock:
            self._jobs.clear()
            self._queue.clear()
