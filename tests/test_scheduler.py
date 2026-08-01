from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from eos.core.scheduler.exceptions import (
    JobAlreadyRegisteredError,
    JobExecutionError,
    JobNotFoundError,
    SchedulerRunningError,
    SchedulerStoppedError,
)
from eos.core.scheduler.job import Job
from eos.core.scheduler.scheduler import Scheduler
from eos.core.scheduler.trigger import OneShotTrigger


class Counter:
    def __init__(self) -> None:
        self.value = 0

    def increment(self) -> None:
        self.value += 1

    def fail(self) -> None:
        raise RuntimeError("Job failed")


def create_job(name: str, callback) -> Job:
    return Job(
        name=name,
        callback=callback,
        trigger=OneShotTrigger(datetime.now(UTC) + timedelta(seconds=1)),
    )


def test_scheduler_initial_state() -> None:
    scheduler = Scheduler()

    assert not scheduler.is_running
    assert scheduler.job_count() == 0


def test_start_scheduler() -> None:
    scheduler = Scheduler()

    scheduler.start()

    assert scheduler.is_running


def test_double_start() -> None:
    scheduler = Scheduler()

    scheduler.start()

    with pytest.raises(SchedulerRunningError):
        scheduler.start()


def test_stop_scheduler() -> None:
    scheduler = Scheduler()

    scheduler.start()
    scheduler.stop()

    assert not scheduler.is_running


def test_double_stop() -> None:
    scheduler = Scheduler()

    with pytest.raises(SchedulerStoppedError):
        scheduler.stop()


def test_register_job() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    assert scheduler.job_count() == 1
    assert scheduler.has_job(job.id)


def test_duplicate_job() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    with pytest.raises(JobAlreadyRegisteredError):
        scheduler.register(job)


def test_unregister_job() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    scheduler.unregister(job.id)

    assert scheduler.job_count() == 0


def test_unregister_unknown_job() -> None:
    scheduler = Scheduler()

    with pytest.raises(JobNotFoundError):
        scheduler.unregister("unknown")


def test_run_job() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    scheduler.start()

    scheduler.run_next()

    assert counter.value == 1
    assert job.execution_count == 1


def test_run_without_start() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    with pytest.raises(SchedulerStoppedError):
        scheduler.run_next()


def test_job_failure() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "failure",
        counter.fail,
    )

    scheduler.register(job)

    scheduler.start()

    with pytest.raises(JobExecutionError):
        scheduler.run_next()


def test_clear() -> None:
    scheduler = Scheduler()

    counter = Counter()

    scheduler.register(
        create_job(
            "a",
            counter.increment,
        )
    )

    scheduler.register(
        create_job(
            "b",
            counter.increment,
        )
    )

    assert scheduler.job_count() == 2

    scheduler.clear()

    assert scheduler.job_count() == 0


def test_has_job() -> None:
    scheduler = Scheduler()

    counter = Counter()

    job = create_job(
        "increment",
        counter.increment,
    )

    scheduler.register(job)

    assert scheduler.has_job(job.id)


def test_empty_queue() -> None:
    scheduler = Scheduler()

    scheduler.start()

    scheduler.run_next()

    assert scheduler.job_count() == 0
