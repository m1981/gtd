# Przegląd wcześniejszego MVP task_classifier_rd

Data: 2026-09-29. Przejrzano lokalny katalog `/Users/michal/PycharmProjects/task_classifier_rd`. Wnioski dotyczą obecnej zawartości źródeł, nie odtworzenia stanu dokładnie sprzed roku. Nie uruchomiono sesji w przeglądarce ani zapytań do płatnego API. Nie odczytywano sekretów ani prywatnych datasetów.

## Co aplikacja miała zaimplementowane

To aplikacja Streamlit/Python z pięcioma trybami: Triage, Planning, Execution, Shopping i Coach. Aktualna ścieżka zapisu korzysta z YAML, mimo obecności SQLAlchemy i pozostałości plików bazy w repozytorium.

| Funkcja w kodzie | Zachowanie | Źródło |
| --- | --- | --- |
| Szybki inbox | Dodanie tekstu; przetwarzanie pierwszego wpisu; pominięcie i usunięcie. | [triage_view.py](/Users/michal/PycharmProjects/task_classifier_rd/views/triage_view.py), TriageService. |
| Klasyfikacja AI | Claude otrzymuje drzewo celów/projektów i tagi; proponuje typ, poprawiony tytuł, projekt, czas, tagi i notatki. | [services.py](/Users/michal/PycharmProjects/task_classifier_rd/services/services.py). |
| Potwierdzanie propozycji | Edytowalny draft; typy Task, Resource, Reference, Project i Incubate; alternatywne/manualne przypisanie projektu i tworzenie projektu. | triage_view.py, DraftItem/TriageService w [repository.py](/Users/michal/PycharmProjects/task_classifier_rd/services/repository.py). |
| Cele i projekty | Widok Planning & Review grupuje projekty, pozwala łączyć je z celami, zmieniać kolejność oraz dodawać elementy ręcznie. | [planning_view.py](/Users/michal/PycharmProjects/task_classifier_rd/views/planning_view.py). |
| Wzbogacanie AI | Uzupełnienie istniejących elementów bez tagów i czasu o tagi, oszacowanie czasu i notatki. Wynik od razu zmienia stan w pamięci i czeka na Save. | PlanningService.enrich_project. |
| Działania | Wyświetlanie nieukończonych zadań aktywnych projektów i filtrowanie tagiem, oznaczanie ukończenia. | ExecutionService, [execution_view.py](/Users/michal/PycharmProjects/task_classifier_rd/views/execution_view.py). |
| Zakupy | Zasoby do pozyskania grupowane według sklepu, oznaczanie pozyskania. | ExecutionService.get_shopping_list, shopping_view.py. |
| Coach | Suma deklarowanych czasów nieukończonych zadań, statystyki ukończeń, AI podsumowujące pracę z ostatnich 7 dni. | [analytics_service.py](/Users/michal/PycharmProjects/task_classifier_rd/services/analytics_service.py), coach_view.py. |
| Zapis i zestawy danych | Wybór datasetu, zmiany w sesji, wskaźnik dirty, jawne Save/Revert, blokada przełączenia przy niezapisanych zmianach. | [app.py](/Users/michal/PycharmProjects/task_classifier_rd/app.py), dataset_io.py. |
| Eksport Todoist | Osobny skrypt pobierający hierarchię projektów/sekcji/zadań i pokazujący drzewo oraz JSON. | [views/projects.py](/Users/michal/PycharmProjects/task_classifier_rd/views/projects.py). Nie jest trybem głównego routera app.py; nie jest dwukierunkową synchronizacją. |

Istotne rozróżnienia: „Next Actions” w kodzie oznacza wszystkie nieukończone zadania aktywnych projektów — nie ma osobnej kontroli zależności i wykonalności następnego kroku. Prognoza czasu jest sumą zapisanych estymat, nie datą realizacji w kalendarzu. Wzbogacanie projektu nie jest wykonanym pełnym planowaniem kolejnych kroków: aktualna metoda modyfikuje istniejące elementy.

## Czego nie uznajemy za działające lub kompletne

1. **Przegląd GTD:** Planning & Review jest ekranem organizowania, a Coach retrospektywą ukończonych zadań. Nie znaleziono prowadzonej sesji pełnego przeglądu z checkpointem, pokryciem waiting/someday i możliwością wznowienia miejsca przerwania.
2. **Zapis po przerwaniu:** nowy inbox i zatwierdzone zmiany czekają na ręczne Save. Draft jest w pamięci sesji. Zapis YAML nadpisuje plik; nie jest projektem trwałych transakcji z odpornością na awarię. To niekorzystne dla użytkownika wracającego po przerwie.
3. **AI dostępne już przy starcie:** app.py zatrzymuje inicjalizację bez klucza Anthropic, zanim użytkownik dojdzie do pracy na danych. Obsługa manualna po błędzie klasyfikacji istnieje, ale nie rozwiązuje braku klucza przy starcie.
4. **Smart Context:** AnalyticsService.smart_filter_tasks wywołuje `PromptBuilder.build_smart_filter_prompt`, której obecna klasa nie definiuje. Wywołanie jest przed blokiem obsługi błędu API. Ścieżka filtra w języku naturalnym jest więc uszkodzona w badanej wersji.
5. **Daty wykonania:** PlanningService.complete_item i ExecutionService.complete_item przełączają `is_completed`, ale nie ustawiają `completed_at`. Coach wymaga obu pól; świeżo odhaczone zadanie bez daty nie trafi do retrospektywy. Osobno obsługa porównania dat aware/naive wymaga poprawy przed użyciem danych ze strefą.
6. **Obciążenie formularzem:** nazwa, typ, przypisanie, czas, tagi, notatki i alternatywne projekty mogą przenosić sporo decyzji na użytkownika. To ryzyko do obserwacji, nie wynik przeprowadzonego badania.
7. **Inbox jako lista tekstów:** brak trwałych identyfikatorów wpisów; szkic i klucze widoku powiązane z treścią. Duplikaty oraz wznowienie sesji wymagają testów i poprawy modelu danych.

## Weryfikacja wykonana w tym przeglądzie

Uruchomiono istniejący zestaw testów z lokalnego środowiska, bez zapisu cache w starym repozytorium i bez wywołań rzeczywistego AI:

```bash
cd /Users/michal/PycharmProjects/task_classifier_rd
PYTHONDONTWRITEBYTECODE=1 HYPOTHESIS_STORAGE_DIRECTORY=/private/tmp/gtd-mvp-hypothesis .venv/bin/python -m pytest -p no:cacheprovider --basetemp=/private/tmp/gtd-mvp-review-tests --tb=short
```

Wynik: **59 passed in 1.08s**. Testy używają mocków AI i plików tymczasowych. Nie dowodzą działania sieci, interfejsu ani skuteczności klasyfikacji na prawdziwym inboxie.

Dodatkowa próba na syntetycznym TaskItem potwierdziła: po `complete_item` mamy `is_completed=True`, `completed_at=None`. Introspekcja potwierdziła brak metody `build_smart_filter_prompt`. Nie naprawiano starego repozytorium.

## Co wykorzystać

Zachować pomysł przetwarzania po jednej rzeczy, szkic do korekty, powiązanie z projektem/celem, oddzielne materiały, listę działań i testy zachowania. Prompty są kandydatem do ponownego sprawdzenia, nie gwarancją jakości AI.

Nie kopiować bez oceny: obowiązkowego AI przy starcie, ręcznego Save, szerokiego formularza, oceny postępu wyłącznie liczbą ukończonych zadań, automatycznego wpisywania wzbogacenia bez wyraźnego rozdzielenia propozycji i faktów. Zalecany nowy zakres: [pierwszy produkt](first-product.md).
