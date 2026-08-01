from eos.infrastructure.database.exceptions import (
    QueryExecutionError,
)
from eos.infrastructure.database.sqlite_manager import SQLiteManager


def test_connect(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    assert db.is_connected is True


def test_disconnect(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.connect()
    db.disconnect()

    assert db.is_connected is False


def test_create_database(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.create_database()

    assert db.is_connected is True


def test_execute_create_table(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.execute("""
        CREATE TABLE users(
            id INTEGER PRIMARY KEY,
            name TEXT
        )
        """)

    assert db.table_exists("users")


def test_insert_and_fetch_one(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.execute("""
        CREATE TABLE users(
            id INTEGER PRIMARY KEY,
            name TEXT
        )
        """)

    db.execute(
        "INSERT INTO users(name) VALUES(?)",
        ("Aditya",),
    )

    user = db.fetch_one(
        "SELECT * FROM users WHERE id=?",
        (1,),
    )

    assert user is not None
    assert user["name"] == "Aditya"


def test_insert_and_fetch_all(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.execute("""
        CREATE TABLE users(
            id INTEGER PRIMARY KEY,
            name TEXT
        )
        """)

    db.executemany(
        "INSERT INTO users(name) VALUES(?)",
        [
            ("Aditya",),
            ("Rahul",),
            ("Aman",),
        ],
    )

    users = db.fetch_all("SELECT * FROM users")

    assert len(users) == 3


def test_table_exists(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.execute("""
        CREATE TABLE sample(
            id INTEGER
        )
        """)

    assert db.table_exists("sample")
    assert db.table_exists("unknown") is False


def test_invalid_query_raises_exception(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")
    import pytest

    with pytest.raises(QueryExecutionError):
        db.execute("INVALID SQL")


def test_context_manager(tmp_path):
    with SQLiteManager(tmp_path / "test.db") as db:
        db.execute("""
            CREATE TABLE demo(
                id INTEGER
            )
            """)

        assert db.table_exists("demo")


def test_begin_commit(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.begin()
    db.commit()


def test_begin_rollback(tmp_path):
    db = SQLiteManager(tmp_path / "test.db")

    db.begin()
    db.rollback()
