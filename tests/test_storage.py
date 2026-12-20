import json
from concurrent.futures import ThreadPoolExecutor

import pytest
from filelock import FileLock
from pydantic import ValidationError

from gtd.storage import ConflictError, JsonStore, StorageError


def test_capture_edit_archive_and_restore_survive_reopening(tmp_path):
    path = tmp_path / "nested" / "gtd.json"
    store = JsonStore(path)
    assert store.load().items == []
    captured = store.add("  Zadzwonić do Ani  ", "Zażółć gęślą jaźń")
    assert JsonStore(path).load().items[0].title == "Zadzwonić do Ani"
    edited = store.update(
        captured.id,
        expected_version=1,
        title="Zadzwonić jutro",
        notes=captured.notes,
        archived=True,
    )
    assert JsonStore(path).load().items[0] == edited
    assert edited.version == 2
    restored = store.update(
        edited.id,
        expected_version=2,
        title=edited.title,
        notes=edited.notes,
        archived=False,
    )
    assert not JsonStore(path).load().items[0].archived
    assert restored.created_at == captured.created_at
    assert restored.notes == "Zażółć gęślą jaźń"


@pytest.mark.parametrize("title", ["", "  \n  ", "x" * 501])
def test_invalid_capture_does_not_change_data(tmp_path, title):
    path = tmp_path / "gtd.json"
    store = JsonStore(path)
    store.add("Zachowaj tę sprawę")
    before = path.read_bytes()
    with pytest.raises(ValidationError):
        store.add(title)
    assert path.read_bytes() == before


@pytest.mark.parametrize(
    "content",
    ["{broken", '{"schema_version": 99, "items": []}', "{}", '{"schema_version": 1}'],
)
def test_corrupt_or_unsupported_data_is_never_overwritten(tmp_path, content):
    path = tmp_path / "gtd.json"
    path.write_text(content)
    store = JsonStore(path)
    with pytest.raises(StorageError, match="Nie został nadpisany"):
        store.load()
    with pytest.raises(StorageError):
        store.add("Nowa sprawa")
    assert path.read_text() == content


def test_duplicate_ids_are_rejected(tmp_path):
    path = tmp_path / "gtd.json"
    store = JsonStore(path)
    store.add("Sprawa")
    data = json.loads(path.read_text())
    data["items"].append(data["items"][0])
    path.write_text(json.dumps(data))
    with pytest.raises(StorageError):
        store.load()


def test_failed_replace_preserves_previous_document(tmp_path, monkeypatch):
    path = tmp_path / "gtd.json"
    store = JsonStore(path)
    store.add("Pierwsza sprawa")
    before = path.read_bytes()

    def fail_replace(*args):
        raise OSError("Disk write failed")

    monkeypatch.setattr("gtd.storage.os.replace", fail_replace)
    with pytest.raises(StorageError):
        store.add("Druga sprawa")
    assert path.read_bytes() == before
    assert not list(tmp_path.glob("*.tmp"))


def test_independent_writers_do_not_lose_items(tmp_path):
    path = tmp_path / "gtd.json"
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda i: JsonStore(path).add(f"Sprawa {i}"), range(30)))
    items = JsonStore(path).load().items
    assert {item.title for item in items} == {f"Sprawa {i}" for i in range(30)}


def test_stale_edit_cannot_overwrite_newer_version(tmp_path):
    store = JsonStore(tmp_path / "gtd.json")
    item = store.add("Oryginalna treść")
    store.update(item.id, expected_version=1, title="Nowa treść", notes="", archived=False)
    with pytest.raises(ConflictError):
        store.update(item.id, expected_version=1, title="Stara treść", notes="", archived=True)
    assert store.load().items[0].title == "Nowa treść"
    assert not store.load().items[0].archived


def test_lock_timeout_is_reported(tmp_path):
    path = tmp_path / "gtd.json"
    with FileLock(str(path) + ".lock"):
        with pytest.raises(StorageError, match="zajęte"):
            JsonStore(path, lock_timeout=0).load()
