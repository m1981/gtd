# GTD lokalnie

Uruchamialny fundament MVP: Streamlit jako interfejs i lokalny plik JSON jako magazyn danych. Aplikacja obsługuje zbieranie spraw do Inbox, edycję treści i notatek, archiwizację, przywracanie oraz eksport danych.

To etap przygotowania środowiska i trwałego zapisu. Projekty, wyjaśnianie spraw, najbliższe działania, kalendarz i przegląd tygodniowy opisane w `docs/` nie są jeszcze zaimplementowane. Archiwizacja nie oznacza wykonania ani wyjaśnienia sprawy.

## Instalacja i uruchomienie

Wymagany jest [uv](https://docs.astral.sh/uv/getting-started/installation/). Projekt używa Pythona 3.13, osobnego środowiska `.venv` i wersji zależności zapisanych w `uv.lock`.

Uruchom polecenia z katalogu repozytorium:

```bash
uv sync --locked
uv run --locked streamlit run app.py
```

Otwórz [http://127.0.0.1:8501](http://127.0.0.1:8501). Zatrzymanie serwera: `Ctrl+C`. Jeżeli Python 3.13 nie jest dostępny, uv może pobrać go podczas synchronizacji.

Na macOS i Linux można także użyć:

```bash
make setup
make run
```

## Dane lokalne

- Przy pierwszym odczycie aplikacja tworzy `data/gtd.json` z pustą listą spraw.
- Dane oraz plik blokady `data/gtd.json.lock` są wyłączone z Git.
- Każdy zapis odczytuje aktualną zawartość pod blokadą, zapisuje plik tymczasowy i atomowo zastępuje plik docelowy. Błąd odczytu lub nieobsługiwany schemat nie powoduje wyzerowania danych.
- Edycja sprawy sprawdza jej wersję. Starszy formularz nie nadpisuje zmian z innej karty. Przycisk „Odśwież listę” pobiera aktualne dane; aplikacja nie odświeża automatycznie niezapisanych formularzy.
- Eksport JSON zawiera cały aktualnie wyświetlany zestaw danych, także archiwum. Przed eksportem odśwież listę, jeśli pracujesz w kilku kartach.
- Zapis atomowy nie zastępuje kopii zapasowej. Pobieraj eksport przed ręcznymi zmianami danych.

Opcjonalnie ustaw inny katalog danych:

```bash
GTD_DATA_DIR=/pełna/ścieżka/do/danych uv run --locked streamlit run app.py
```

Ścieżka względna w `GTD_DATA_DIR` jest liczona od katalogu repozytorium. Zmienną ustawia się w powłoce lub konfiguracji uruchomienia IDE; aplikacja nie wczytuje plików `.env` automatycznie.

Przywrócenie eksportu: zatrzymaj aplikację, zachowaj kopię dotychczasowego pliku, umieść eksport pod nazwą `gtd.json` w katalogu danych i uruchom aplikację ponownie. Import przez interfejs nie jest częścią tego etapu.

Konfiguracja zakłada jednego użytkownika i lokalny dysk. Serwer nasłuchuje wyłącznie na `127.0.0.1`; nie ma logowania ani obsługi wdrożenia zespołowego. Blokada chroni lokalne zapisy, ale nie stanowi rozwiązania dla współdzielonego dysku sieciowego lub synchronizacji chmurowej.

## Kontrola jakości

```bash
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
```

Alternatywnie: `make check`. Testy korzystają z katalogów tymczasowych i nie zmieniają danych użytkownika. Obejmują trwałość zapisu, awarie zapisu, niepoprawne dane, równoczesne operacje i formularze Streamlit przez `AppTest`.

## PyCharm

1. Ustaw interpreter projektu na `.venv/bin/python` (Windows: `.venv\Scripts\python.exe`).
2. Utwórz konfigurację Python z nazwą modułu `streamlit`.
3. Ustaw parametry `run app.py` i katalog roboczy na katalog repozytorium.
4. Opcjonalnie dodaj zmienną `GTD_DATA_DIR` w konfiguracji uruchomienia.

## Struktura

```text
app.py                   interfejs Streamlit
src/gtd/config.py        lokalizacja danych
src/gtd/models.py        walidacja i wersja schematu JSON
src/gtd/storage.py       odczyt i atomowe operacje zapisu
tests/                   testy magazynu danych i interfejsu
.streamlit/config.toml   lokalny serwer i wygląd
pyproject.toml           zależności i konfiguracja narzędzi
uv.lock                  konkretne wersje zależności
data/gtd.json            lokalne dane, tworzone automatycznie
docs/                    dokumentacja biznesowa GTD
```

Logika danych nie zależy od Streamlit. `st.session_state` przechowuje stan formularzy i wyświetloną migawkę, natomiast źródłem trwałych danych jest JSON.

## Dokumentacja

- [Metoda GTD i przepływ decyzji](docs/gtd-metoda-i-diagram.md)
- [Słownik pojęć](docs/glossary.md)
- [Diagramy z sześciu perspektyw](docs/gtd-perspektywy-diagramy.md)
- [Uruchamianie Streamlit](https://docs.streamlit.io/develop/concepts/architecture/run-your-app)
- [Konfiguracja Streamlit](https://docs.streamlit.io/develop/api-reference/configuration/config.toml)
- [Testowanie przez AppTest](https://docs.streamlit.io/develop/api-reference/app-testing/st.testing.v1.apptest)
