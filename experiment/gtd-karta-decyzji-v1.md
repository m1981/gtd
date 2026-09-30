# GTD z celami — karta decyzji v1

Data: 2026-09-14. Wersja karty: 0.1.

Status: zakres v1 zatwierdzony przez użytkownika; decyzje D1–D5 są rekomendacjami do przyjęcia. Karta nie stanowi wyniku weryfikacji formalnej.

## Zatwierdzony zakres

Aplikacja dla jednej osoby: cele, projekty i następne działania; deklarowanie dostępności i przyjmowanie zobowiązań; plan przydziałów pracy; rejestrowanie wykonania, wyników i blokad; rozstrzyganie konfliktów oraz historia. Integracje i wykonywanie działań przez agentów pozostają poza pierwszą wersją.

## Pięć decyzji

| ID | Rekomendowana decyzja | Reguła działania i konsekwencja |
| --- | --- | --- |
| D1 — Rezerwacje | Stały, powtarzalny plan, chroniący czas już aktywnych celów. | Planowanie w slotach po 30 minut, w cyklu 7 × 24 godziny. Najpierw rezerwujemy czas na obsługę systemu oraz bufor na nieplanowane sprawy. Wielkości obu pozycji deklaruje użytkownik. Każdy cel otrzymuje Q minut w cyklu, w kolejnych wolnych, odpowiednich slotach. Q jest dodatnią wielokrotnością 30 minut. Nowy cel można aktywować tylko po przydzieleniu jego slotów bez naruszenia istniejących zobowiązań. Priorytet decyduje o wolnym czasie, nie odbiera cudzej rezerwacji. Wykonanie bieżącej pracy nie usuwa przyszłych rezerwacji. |
| D2 — Czas i rozliczenie | Wspólny limit T = 7 × 24 godziny oraz osobny termin D dla każdego przydziału. | Pierwsza porcja Q jest należna najpóźniej po T od aktywacji; następna najpóźniej po T od zakończenia poprzedniej pełnej porcji Q. Liczy się czas upływający także przy zamkniętej aplikacji. Częściową pracę sumujemy w minutach; nie zeruje ona licznika pełnej porcji. Jedna minuta zasila jeden przydział. Przesunięcie slotu wymaga zachowania wszystkich należnych D i dalszej wykonalności cyklicznego planu. Wykonanie dokładnie w D jest terminowe. Termin już utworzonego przydziału pozostaje w historii; odnowienie zobowiązania tworzy nowy rekord. |
| D3 — Blokada | Zachowujemy przyszłe rezerwacje; niewykorzystany bieżący slot można tymczasowo oddać innemu działaniu. | Blokada nie zeruje historii ani automatycznie nie przesuwa D. Jeśli przydział nie zostanie wykonany w terminie, zapisujemy ten fakt oraz przyczynę — nie utożsamiamy blokady z błędem przydzielania czasu. Tymczasowe wykorzystanie slotu nie daje innemu celowi praw do przyszłych slotów. Po przekroczeniu B wymagana jest decyzja w czasie R; brak decyzji pozostaje naruszeniem. Po odblokowaniu sprawdzamy kontynuację i plan. Samo odblokowanie nie ustanawia nowej daty aktywacji. |
| D4 — Przeciążenie | System proponuje rozwiązanie, użytkownik decyduje o zmianie zobowiązań. | Po utracie pojemności aplikacja wskazuje dotknięte przydziały, zachowuje wykonalne rezerwacje pozostałych celów i wstrzymuje przyjmowanie nowych zobowiązań do rozwiązania konfliktu. Proponowane rozwiązania: dodatkowa dostępność, zmiana przyszłego Q, zmiana terminu lub zawieszenie wybranego celu. Zmiana obowiązuje od zapisanej chwili; nie usuwa wcześniejszego naruszenia. Decyzja otrzymuje termin R. Jej brak nie zatrzymuje pracy innych celów ani automatycznie nie rozwiązuje konfliktu. |
| D5 — Uprawnienia i fakty | Użytkownik potwierdza pracę, postęp i decyzje; aplikacja egzekwuje mechanikę zapisów i planu. | Aplikacja automatycznie liczy terminy, sprawdza rezerwacje, rejestruje przekroczenia i przedstawia propozycje. Użytkownik deklaruje rzeczywiste wykonanie, dołącza wynik lub dowód postępu i potwierdza zmianę zakresu, terminu, statusu oraz osiągnięcie celu. Pracę poza planem również można zapisać; nie usprawiedliwia to automatycznie wypartego zobowiązania. Poprawki do faktów zachowują ślad wcześniejszego zapisu i przyczynę korekty. |

## Doprecyzowania

- T oznacza maksymalny odstęp czasu, a nie rozliczenie „raz w tygodniu kalendarzowym”. Model używa stałych slotów czasu upływającego; aplikacja prezentuje daty w wybranej strefie. Zmiana lokalnej dostępności, także związana ze zmianą czasu, wymaga sprawdzenia planu.
- Przyjęcie D1–D2 ograniczy v1 do wspólnego T. Poszczególne cele mogą mieć różne Q. Nie stanowi to jeszcze dowodu braku zagłodzenia — sprawdzimy również granicę aktywacji i zmianę planu między cyklami.
- B (granica blokady), E (okres bez postępu), R (czas na decyzję), Q oraz dostępność i czas obsługi są obowiązkowymi danymi konfiguracji. Ich konkretne wartości mogą różnić się między celami; nie musimy wybierać ich teraz dla przyszłych celów użytkownika.
- B, E i R nie resetują się od samego przypomnienia lub edycji opisu. Wydłużenie próby lub zmiana zobowiązania jest osobną, jawną decyzją z zachowaniem dotychczasowej historii.
- Przy nakładających się sprawach administracyjnych obsługujemy wcześniejszy termin; remis rozstrzyga starsza data utworzenia, a następnie identyfikator. Obsługa korzysta z zadeklarowanego czasu administracyjnego. Jeżeli go brakuje, powstaje konflikt pojemności, a nie ukryty przydział bez kosztu.
- Gwarancję przydziału dla stale gotowych celów badamy osobno od obsługi blokad, zakłóceń dostępności i odstępstw użytkownika od planu. Historia obejmuje wszystkie te sytuacje.

## Następny krok

Po rozstrzygnięciu D1–D5 aktualizujemy tabelę v0.3 i zapisujemy mały model: trzy cele, jeden wykonawca, cykliczne sloty, blokada oraz spadek dostępności. Pierwsze sprawdzenia obejmą brak odbierania rezerwacji, terminy Q/T, aktywację w trakcie cyklu i zachowanie historii po zmianach. Kodowanie aplikacji pozostaje późniejszym etapem.
