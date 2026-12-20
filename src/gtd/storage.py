"""Locked read-modify-write transactions with atomic JSON replacement."""

import os
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile

from filelock import FileLock, Timeout
from pydantic import ValidationError

from gtd.models import Document, InboxItem, utc_now


class StorageError(Exception):
    """An actionable storage failure safe to display in the UI."""


class ConflictError(StorageError):
    """The displayed item was changed in another session."""


class JsonStore:
    def __init__(self, path: Path, *, lock_timeout: float = 5) -> None:
        self.path = path
        self.lock_timeout = lock_timeout

    @contextmanager
    def _locked(self) -> Iterator[None]:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with FileLock(str(self.path) + ".lock", timeout=self.lock_timeout):
                yield
        except Timeout as exc:
            raise StorageError("Dane są zajęte. Spróbuj ponownie za chwilę.") from exc
        except OSError as exc:
            raise StorageError(
                "Nie można odczytać lub zapisać danych. "
                "Sprawdź uprawnienia do katalogu i wolne miejsce na dysku."
            ) from exc

    def _read(self) -> Document:
        if not self.path.exists():
            return Document(schema_version=1, items=[])
        try:
            return Document.model_validate_json(self.path.read_bytes())
        except ValidationError as exc:
            raise StorageError(
                "Plik danych jest uszkodzony lub ma nieobsługiwany format. "
                "Nie został nadpisany. Przywróć poprawną kopię JSON."
            ) from exc

    def _write(self, document: Document) -> None:
        temporary_path = None
        try:
            with NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.path.parent,
                prefix=f".{self.path.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary:
                temporary_path = Path(temporary.name)
                temporary.write(document.model_dump_json(indent=2) + "\n")
                temporary.flush()
                os.fsync(temporary.fileno())
            os.replace(temporary_path, self.path)
        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)

    def load(self) -> Document:
        with self._locked():
            document = self._read()
            if not self.path.exists():
                self._write(document)
            return document

    def add(self, title: str, notes: str = "") -> InboxItem:
        item = InboxItem(title=title, notes=notes)
        with self._locked():
            document = self._read()
            document.items.append(item)
            self._write(document)
        return item

    def update(
        self,
        item_id: str,
        *,
        expected_version: int,
        title: str,
        notes: str,
        archived: bool,
    ) -> InboxItem:
        with self._locked():
            document = self._read()
            for index, item in enumerate(document.items):
                if item.id != item_id:
                    continue
                if item.version != expected_version:
                    raise ConflictError(
                        "Ta sprawa została zmieniona w innej karcie. "
                        "Odśwież listę i sprawdź aktualną treść przed ponownym zapisem."
                    )
                updated = InboxItem.model_validate(
                    item.model_dump()
                    | {
                        "title": title,
                        "notes": notes,
                        "archived": archived,
                        "version": item.version + 1,
                        "updated_at": utc_now(),
                    }
                )
                document.items[index] = updated
                self._write(document)
                return updated
            raise ConflictError("Nie znaleziono sprawy. Odśwież listę.")
