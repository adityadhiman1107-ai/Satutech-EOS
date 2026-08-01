import pytest

from eos.infrastructure.storage.exceptions import (
    FileNotFoundError,
    StorageReadError,
)
from eos.infrastructure.storage.file_storage import FileStorage
from eos.infrastructure.storage.json_storage import JsonStorage

# =========================================================
# FileStorage Tests
# =========================================================


def test_exists(tmp_path):
    storage = FileStorage()

    file = tmp_path / "demo.txt"

    assert storage.exists(file) is False

    file.write_text("hello")

    assert storage.exists(file) is True


def test_create_directory(tmp_path):
    storage = FileStorage()

    directory = tmp_path / "folder"

    storage.create_directory(directory)

    assert directory.exists()
    assert directory.is_dir()


def test_write_and_read_text(tmp_path):
    storage = FileStorage()

    file = tmp_path / "sample.txt"

    storage.write_text(file, "EOS")

    assert storage.read_text(file) == "EOS"


def test_delete_file(tmp_path):
    storage = FileStorage()

    file = tmp_path / "delete.txt"

    file.write_text("data")

    storage.delete(file)

    assert not file.exists()


def test_copy_file(tmp_path):
    storage = FileStorage()

    source = tmp_path / "source.txt"
    destination = tmp_path / "copy.txt"

    source.write_text("EOS")

    storage.copy(source, destination)

    assert destination.exists()
    assert destination.read_text() == "EOS"


def test_move_file(tmp_path):
    storage = FileStorage()

    source = tmp_path / "move.txt"
    destination = tmp_path / "moved.txt"

    source.write_text("EOS")

    storage.move(source, destination)

    assert destination.exists()
    assert not source.exists()


def test_read_missing_file(tmp_path):
    storage = FileStorage()

    with pytest.raises(FileNotFoundError):
        storage.read_text(tmp_path / "missing.txt")


def test_delete_missing_file(tmp_path):
    storage = FileStorage()

    with pytest.raises(FileNotFoundError):
        storage.delete(tmp_path / "missing.txt")


# =========================================================
# JsonStorage Tests
# =========================================================


def test_write_and_read_json(tmp_path):
    storage = JsonStorage()

    file = tmp_path / "config.json"

    data = {
        "name": "EOS",
        "version": 1,
    }

    storage.write_json(file, data)

    loaded = storage.read_json(file)

    assert loaded == data


def test_invalid_json(tmp_path):
    storage = JsonStorage()

    file = tmp_path / "broken.json"

    file.write_text("{ invalid json }")

    with pytest.raises(StorageReadError):
        storage.read_json(file)


def test_missing_json(tmp_path):
    storage = JsonStorage()

    with pytest.raises(FileNotFoundError):
        storage.read_json(tmp_path / "missing.json")


def test_json_exists(tmp_path):
    storage = JsonStorage()

    file = tmp_path / "demo.json"

    storage.write_json(file, {"a": 1})

    assert storage.exists(file)
