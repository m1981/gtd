"""Run with: uv run --locked streamlit run app.py."""

import streamlit as st
from pydantic import ValidationError

from gtd.config import data_path
from gtd.models import InboxItem
from gtd.storage import JsonStore, StorageError


def saved(message: str) -> None:
    st.session_state["notice"] = message
    st.rerun()


def render_item(store: JsonStore, item: InboxItem) -> None:
    # Versioned keys retain the form's version across reruns. A stale form must
    # never overwrite an edit made by another tab or process.
    with st.expander(item.title):
        with st.form(f"edit_{item.id}_{item.version}"):
            title = st.text_input("Treść sprawy", value=item.title, max_chars=500)
            notes = st.text_area("Notatki", value=item.notes, max_chars=10_000)
            save = st.form_submit_button("Zapisz zmiany")
            archive = st.form_submit_button("Przywróć do Inbox" if item.archived else "Archiwizuj")
        if save or archive:
            try:
                store.update(
                    item.id,
                    expected_version=item.version,
                    title=title,
                    notes=notes,
                    archived=not item.archived if archive else item.archived,
                )
            except ValidationError:
                st.error("Wpisz treść sprawy (1–500 znaków). Notatki mogą mieć do 10 000 znaków.")
            except StorageError as exc:
                st.error(str(exc))
            else:
                saved("Zapisano zmiany.")


def main() -> None:
    st.set_page_config(page_title="GTD · Inbox", page_icon="✓", layout="centered")
    store = JsonStore(data_path())
    st.title("GTD")
    st.caption("Zapisz to, co zajmuje Twoją uwagę.")

    with st.sidebar:
        st.header("Moje sprawy")
        view = st.radio("Widok", ["Inbox", "Archiwum"], label_visibility="collapsed")
        refresh = st.button("Odśwież listę")

    # Keep the displayed snapshot during form submission to detect stale edits.
    # Refresh or a successful mutation reloads it from disk on the next rerun.
    if refresh or st.session_state.pop("reload_data", False):
        st.session_state.pop("document", None)
    try:
        if "document" not in st.session_state:
            st.session_state["document"] = store.load()
        document = st.session_state["document"]
    except StorageError as exc:
        st.error(str(exc))
        st.stop()

    if notice := st.session_state.pop("notice", None):
        st.success(notice)

    with st.sidebar:
        st.metric("W Inbox", sum(not item.archived for item in document.items))
        st.caption("Archiwizacja zachowuje sprawę. Nie oznacza jej wykonania.")
        st.download_button(
            "Eksportuj JSON",
            data=document.model_dump_json(indent=2),
            file_name="gtd-export.json",
            mime="application/json",
        )
        st.caption(
            "Eksport obejmuje aktualnie wyświetloną listę i archiwum. "
            "Odśwież listę, aby uwzględnić zmiany z innych kart."
        )

    st.header(view)
    if view == "Inbox":
        with st.form("capture", clear_on_submit=False):
            title = st.text_input("Co chcesz zapisać?", max_chars=500, key="capture_title")
            notes = st.text_area("Notatki (opcjonalnie)", max_chars=10_000, key="capture_notes")
            submitted = st.form_submit_button("Dodaj do Inbox", type="primary")
        if submitted:
            try:
                store.add(title, notes)
            except ValidationError:
                st.error("Wpisz treść sprawy (1–500 znaków). Notatki mogą mieć do 10 000 znaków.")
            except StorageError as exc:
                st.error(str(exc))
            else:
                st.session_state["clear_capture"] = True
                saved("Dodano sprawę do Inbox.")

    items = [item for item in document.items if item.archived == (view == "Archiwum")]
    if not items:
        st.info(
            "Inbox jest pusty. Dodaj pierwszą sprawę."
            if view == "Inbox"
            else "Archiwum jest puste."
        )
    for item in reversed(items):
        render_item(store, item)


if __name__ == "__main__":
    if st.session_state.pop("clear_capture", False):
        st.session_state["capture_title"] = ""
        st.session_state["capture_notes"] = ""
    if "notice" in st.session_state:
        st.session_state["reload_data"] = True
    main()
