import sqlite3

from eos.infrastructure.database.connection import DatabaseConnection


def test_database_path_is_created(tmp_path):
    db_path = tmp_path / "test.db"

    db = DatabaseConnection(db_path)

    assert db.database_path == db_path


def test_connection_is_created(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    assert db.is_connected is False

    connection = db.connection

    assert isinstance(connection, sqlite3.Connection)
    assert db.is_connected is True


def test_cursor_creation(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    cursor = db.cursor()

    assert isinstance(cursor, sqlite3.Cursor)


def test_commit(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY)")

    db.commit()


def test_rollback(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY)")

    db.rollback()


def test_close_connection(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    _ = db.connection

    assert db.is_connected

    db.close()

    assert db.is_connected is False


def test_context_manager(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    with db as connection:
        assert isinstance(connection, sqlite3.Connection)

    assert db.is_connected is False


def test_connection_reopens_after_close(tmp_path):
    db = DatabaseConnection(tmp_path / "test.db")

    first = db.connection

    db.close()

    second = db.connection

    assert first is not second
