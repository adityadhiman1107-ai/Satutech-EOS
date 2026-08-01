from __future__ import annotations

from datetime import timedelta

import pytest

from eos.core.memory.exceptions import (
    MemoryAlreadyExistsError,
    MemoryCapacityExceededError,
    MemoryNotFoundError,
)
from eos.core.memory.manager import MemoryManager
from eos.core.memory.memory import Memory
from eos.core.memory.models import MemoryRecord
from eos.core.memory.policy import MemoryPolicy
from eos.core.memory.retrieval import ExactMatchRetrieval, TagRetrieval
from eos.core.memory.store import MemoryStore


class InMemoryStore(MemoryStore):
    def __init__(self) -> None:
        self._items: dict[str, Memory] = {}

    def save(
        self,
        memory: Memory,
    ) -> None:
        self._items[memory.key] = memory

    def get(
        self,
        key: str,
    ) -> Memory:
        return self._items[key]

    def delete(
        self,
        key: str,
    ) -> None:
        del self._items[key]

    def exists(
        self,
        key: str,
    ) -> bool:
        return key in self._items

    def all(
        self,
    ) -> tuple[Memory, ...]:
        return tuple(self._items.values())

    def clear(
        self,
    ) -> None:
        self._items.clear()

    def count(
        self,
    ) -> int:
        return len(self._items)


def create_memory(
    key: str,
    value: object = "value",
    tags: tuple[str, ...] = (),
) -> Memory:
    return Memory(
        MemoryRecord(
            key=key,
            value=value,
            tags=tags,
        )
    )


# ---------------------------------------------------------
# Models
# ---------------------------------------------------------


def test_memory_record() -> None:
    record = MemoryRecord(
        key="name",
        value="EOS",
    )

    assert record.key == "name"
    assert record.value == "EOS"


def test_empty_key() -> None:
    with pytest.raises(ValueError):
        MemoryRecord(
            key="",
        )


# ---------------------------------------------------------
# Memory
# ---------------------------------------------------------


def test_memory_wrapper() -> None:
    memory = create_memory("user")

    assert memory.key == "user"


def test_has_tag() -> None:
    memory = create_memory(
        "user",
        tags=("ai",),
    )

    assert memory.has_tag("ai")
    assert not memory.has_tag("robot")


# ---------------------------------------------------------
# Policy
# ---------------------------------------------------------


def test_policy_capacity() -> None:
    policy = MemoryPolicy(
        max_memories=2,
    )

    assert policy.can_store(0)
    assert policy.can_store(1)
    assert not policy.can_store(2)


def test_policy_ttl() -> None:
    policy = MemoryPolicy(
        ttl=timedelta(days=1),
    )

    memory = create_memory("user")

    future = memory.created_at + timedelta(days=2)

    assert policy.is_expired(
        memory,
        now=future,
    )


# ---------------------------------------------------------
# Retrieval
# ---------------------------------------------------------


def test_exact_retrieval() -> None:
    strategy = ExactMatchRetrieval()

    memory = create_memory("user")

    result = strategy.retrieve(
        (memory,),
        "user",
    )

    assert len(result) == 1


def test_tag_retrieval() -> None:
    strategy = TagRetrieval()

    memory = create_memory(
        "user",
        tags=("ai",),
    )

    result = strategy.retrieve(
        (memory,),
        "ai",
    )

    assert len(result) == 1


# ---------------------------------------------------------
# Manager
# ---------------------------------------------------------


def test_save_memory() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    memory = create_memory("user")

    manager.save(memory)

    assert manager.count() == 1


def test_duplicate_memory() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    memory = create_memory("user")

    manager.save(memory)

    with pytest.raises(
        MemoryAlreadyExistsError,
    ):
        manager.save(memory)


def test_get_memory() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    memory = create_memory("user")

    manager.save(memory)

    assert manager.get("user").key == "user"


def test_missing_memory() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    with pytest.raises(
        MemoryNotFoundError,
    ):
        manager.get("missing")


def test_delete_memory() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    memory = create_memory("user")

    manager.save(memory)
    manager.delete("user")

    assert manager.count() == 0


def test_search() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    manager.save(create_memory("user"))

    assert len(manager.search("user")) == 1


def test_clear() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
    )

    manager.save(create_memory("a"))
    manager.save(create_memory("b"))

    manager.clear()

    assert manager.count() == 0


def test_capacity_limit() -> None:
    manager = MemoryManager(
        InMemoryStore(),
        ExactMatchRetrieval(),
        MemoryPolicy(
            max_memories=1,
        ),
    )

    manager.save(create_memory("a"))

    with pytest.raises(
        MemoryCapacityExceededError,
    ):
        manager.save(create_memory("b"))
