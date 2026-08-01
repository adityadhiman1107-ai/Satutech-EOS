"""
EOS Scheduler Job Queue
~~~~~~~~~~~~~~~~~~~~~~~

Thread-safe priority queue used by the EOS Scheduler.
"""

from __future__ import annotations

import heapq
from threading import RLock

from .job import Job


class JobQueue:
    """
    Thread-safe priority queue for scheduler jobs.

    Lower priority values are executed first.
    """

    def __init__(self) -> None:
        self._queue: list[tuple[int, int, Job]] = []
        self._counter = 0
        self._lock = RLock()

    def push(
        self,
        job: Job,
        priority: int = 0,
    ) -> None:
        """
        Insert a job into the queue.
        """
        with self._lock:
            heapq.heappush(
                self._queue,
                (priority, self._counter, job),
            )
            self._counter += 1

    def pop(self) -> Job:
        """
        Remove and return the highest-priority job.
        """
        with self._lock:
            _, _, job = heapq.heappop(self._queue)
            return job

    def peek(self) -> Job:
        """
        Return the next job without removing it.
        """
        with self._lock:
            return self._queue[0][2]

    def clear(self) -> None:
        """
        Remove all queued jobs.
        """
        with self._lock:
            self._queue.clear()
            self._counter = 0

    def is_empty(self) -> bool:
        """
        Returns True if the queue is empty.
        """
        with self._lock:
            return not self._queue

    def size(self) -> int:
        """
        Returns the number of queued jobs.
        """
        with self._lock:
            return len(self._queue)

    def __len__(self) -> int:
        return self.size()

    def __bool__(self) -> bool:
        return not self.is_empty()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}" f"(size={self.size()})"
