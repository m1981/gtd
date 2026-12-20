from pathlib import Path

from streamlit.testing.v1 import AppTest

from gtd.storage import JsonStore

APP = Path(__file__).resolve().parents[1] / "app.py"


def click(app, label):
    next(button for button in app.button if button.label == label).click().run()
    assert not app.exception


def test_capture_edit_archive_restore_and_fresh_session(tmp_path, monkeypatch):
    monkeypatch.setenv("GTD_DATA_DIR", str(tmp_path))
    app = AppTest.from_file(APP).run()
    assert not app.exception
    app.text_input(key="capture_title").set_value("Pierwsza sprawa")
    app.text_area(key="capture_notes").set_value("Ważne szczegóły")
    click(app, "Dodaj do Inbox")
    assert app.text_input(key="capture_title").value == ""
    assert app.expander[0].label == "Pierwsza sprawa"

    title = next(field for field in app.text_input if field.label == "Treść sprawy")
    title.set_value("Poprawiona sprawa")
    click(app, "Zapisz zmiany")
    click(app, "Archiwizuj")
    assert not app.expander
    app.radio[0].set_value("Archiwum").run()
    assert app.expander[0].label == "Poprawiona sprawa"
    click(app, "Przywróć do Inbox")
    fresh = AppTest.from_file(APP).run()
    assert not fresh.exception
    assert fresh.expander[0].label == "Poprawiona sprawa"
    assert JsonStore(tmp_path / "gtd.json").load().items[0].notes == "Ważne szczegóły"


def test_blank_capture_shows_validation_error(tmp_path, monkeypatch):
    monkeypatch.setenv("GTD_DATA_DIR", str(tmp_path))
    app = AppTest.from_file(APP).run()
    app.text_input(key="capture_title").set_value("   ")
    click(app, "Dodaj do Inbox")
    assert app.error
    assert JsonStore(tmp_path / "gtd.json").load().items == []


def test_stale_form_does_not_overwrite_another_session(tmp_path, monkeypatch):
    monkeypatch.setenv("GTD_DATA_DIR", str(tmp_path))
    store = JsonStore(tmp_path / "gtd.json")
    item = store.add("Pierwsza wersja")
    app = AppTest.from_file(APP).run()
    store.update(
        item.id, expected_version=1, title="Zmiana w drugiej karcie", notes="", archived=False
    )
    title = next(field for field in app.text_input if field.label == "Treść sprawy")
    title.set_value("Nieaktualna edycja")
    click(app, "Zapisz zmiany")
    assert "innej karcie" in app.error[0].value
    assert store.load().items[0].title == "Zmiana w drugiej karcie"
    click(app, "Odśwież listę")
    assert app.expander[0].label == "Zmiana w drugiej karcie"


def test_corrupt_file_shows_error_without_resetting_data(tmp_path, monkeypatch):
    monkeypatch.setenv("GTD_DATA_DIR", str(tmp_path))
    path = tmp_path / "gtd.json"
    path.write_text("broken")
    app = AppTest.from_file(APP).run()
    assert not app.exception
    assert "Nie został nadpisany" in app.error[0].value
    assert path.read_text() == "broken"
