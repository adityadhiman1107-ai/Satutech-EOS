import time

from eos.infrastructure.cache.memory_cache import MemoryCache
from eos.infrastructure.cache.ttl_cache import TTLCache

# =========================================================
# MemoryCache Tests
# =========================================================


def test_set_and_get():
    cache = MemoryCache()

    cache.set("name", "EOS")

    assert cache.get("name") == "EOS"


def test_get_default():
    cache = MemoryCache()

    assert cache.get("missing", "default") == "default"


def test_exists():
    cache = MemoryCache()

    cache.set("key", 100)

    assert cache.exists("key") is True
    assert cache.exists("unknown") is False


def test_remove():
    cache = MemoryCache()

    cache.set("key", "value")

    cache.remove("key")

    assert cache.exists("key") is False


def test_clear():
    cache = MemoryCache()

    cache.set("a", 1)
    cache.set("b", 2)

    cache.clear()

    assert cache.size() == 0


def test_size():
    cache = MemoryCache()

    cache.set("a", 1)
    cache.set("b", 2)

    assert cache.size() == 2


def test_magic_methods():
    cache = MemoryCache()

    cache["user"] = "Aditya"

    assert cache["user"] == "Aditya"
    assert "user" in cache
    assert len(cache) == 1

    del cache["user"]

    assert len(cache) == 0


# =========================================================
# TTLCache Tests
# =========================================================


def test_ttl_set_and_get():
    cache = TTLCache()

    cache.set("token", "abc", ttl=5)

    assert cache.get("token") == "abc"


def test_ttl_expiration():
    cache = TTLCache()

    cache.set("token", "abc", ttl=0.1)

    time.sleep(0.2)

    assert cache.get("token") is None


def test_cleanup():
    cache = TTLCache()

    cache.set("a", 1, ttl=0.1)
    cache.set("b", 2, ttl=5)

    time.sleep(0.2)

    cache.cleanup()

    assert cache.exists("a") is False
    assert cache.exists("b") is True


def test_remove_expiry():
    cache = TTLCache()

    cache.set("x", 100, ttl=5)

    cache.remove("x")

    assert cache.exists("x") is False


def test_clear_ttl_cache():
    cache = TTLCache()

    cache.set("a", 1, ttl=5)
    cache.set("b", 2, ttl=5)

    cache.clear()

    assert cache.size() == 0


def test_overwrite_value():
    cache = TTLCache()

    cache.set("count", 1, ttl=5)
    cache.set("count", 2, ttl=5)

    assert cache.get("count") == 2
