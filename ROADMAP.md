# GTD — roadmapa i bramka do produktu

Aktualizacja: 2026-09-15, po v0.9. Źródło zaakceptowanych reguł: [U1–U7](gtd-ustalenia-v1-2026-09-15.md). Aktualny model: [v0.9](README-v0-9.md).

## Co już wykonano

| Obszar | Stan i znaczenie |
| --- | --- |
| Zakres jednoosobowego produktu v1 | Zatwierdzony. |
| Wymagania W1–W8 | Zapisane; nie oznacza to pełnej weryfikacji wszystkich własności. |
| Zaległość, wykonanie, jedna sprawa celu i swobodny wybór kolejki | U1–U7 zatwierdzone; model v0.6 wykonany i sprawdzony w ograniczonym zakresie. |
| Zawieszenie, przegląd, wznowienie tej samej tożsamości | Wykonane i sprawdzone w ograniczonym zakresie w v0.7. |
| Zmiana zakresu, wersjonowanie i raport sukcesów | Wykonany wariant modelu v0.8, także przy zaległości i zawieszeniu. Protokół płatnej edycji przed odpowiedzią jest jawnym założeniem próby. |
| Ograniczone odnowienie blokady | Wykonane w v0.9: podstawa, reakcja, warunki wyjścia/końca i współdziałanie z E, z zachowaniem historii. Sprawdzenia ograniczone do opisanych konfiguracji. |
| Odtwarzalność | Dostępne źródła, wyniki, ślady błędów i instrukcje. Starsze wersje zachowane. |

## Co jeszcze przed nami

| Etap | Konkretna pozostała praca | Warunek zakończenia |
| --- | --- | --- |
| 1. Semantyka blokad — wykonany model v0.9 | Ograniczone odnowienie i jego sprawdzenia są wykonane. Parametry i prognozowanie przyszłych reakcji nadal wymagają oceny w etapach 2–3. | Osiągnięto wykonywalne przejścia i ograniczone sprawdzenia W5/W6 bez zerowania historii; nie jest to pełny dowód procesu. |
| 2. Domknięcie polityki administracji i konfliktów | Koszt nieudanej/przerwanej obsługi; naprawa globalnego konfliktu powiązanego ze sprawą celu; możliwość połączenia edycji zakresu z dalszą decyzją; ogólniejsza zmiana Q/planu. | Rozdzielenie zaakceptowanej polityki od technicznych założeń i przetestowanie wybranych ścieżek naprawy. |
| 3. Weryfikacja przed rdzeniem produktu | Parametry docelowe i granice zastosowania modelu, niezależne sprawdzenie kluczowych własności wybranym narzędziem, przegląd pozostałych luk W1–W8. | Jawny raport, co jest gwarantowane, pod jakimi założeniami i co pozostaje ryzykiem. Sam wzrost liczby scenariuszy nie zamyka etapu. |
| 4. Rdzeń aplikacji | Model danych i wykonywalne operacje produktu, walidacja, testy integracyjne. | Działający rdzeń realizujący zaakceptowaną specyfikację. Obecne skrypty weryfikacyjne nie są tym rdzeniem. |
| 5. Trwały zapis i korekty | Zachowanie historii, poprawki faktów z audytem, transakcje, restart/odtwarzanie, czas rzeczywisty i kalendarz. | Sprawdzone zachowanie przy awarii, ponowieniu operacji i korekcie danych. Specyfikację tego etapu należy przygotować przed jego implementacją. |
| 6. Interfejs | Cele, projekty, działania, plan, rejestracja wyników, jedna sprawa na cel, przeglądy i raport wersji. | Użytkownik przechodzi codzienny proces bez znajomości szczegółów modelu. |
| 7. Pilotaż jednej osoby | Użycie w realnym tygodniu pracy, pomiar kosztu obsługi, korekta uciążliwych reguł i zachowania przy zakłóceniach. | Ocena przydatności i decyzja, czy v1 nadaje się do regularnego używania. |

Etapy rdzenia i zapisu będą wymagały wspólnego projektu danych; tabela pokazuje zakres, nie obietnicę ścisłego rozdzielenia prac. Integracje i wykonywanie działań przez agentów pozostają poza zatwierdzoną v1.

## Aktualna bramka

**Nie rozpoczęto implementacji produktu.** Istnieje wspólny model z ograniczonymi wynikami, ale nie pełny dowód procesu. Nie ma wyniku niezależnego model checkera ani dowodu dla produkcyjnych 336 slotów. Nie wszystkie D1–D5 i parametry są zatwierdzone; akceptacja U1–U7 dotyczy ich określonych fragmentów.

Nie podajemy procentu ukończenia: zbudowany model i przyszła aplikacja mają różny zakres, a czas implementacji nie został oszacowany.

**Najbliższy krok:** etap 2 — jedna kompletna operacja naprawy konfliktu pojemności powiązanego ze sprawą celu, z jawnym kosztem i zachowaniem terminów. Celem jest ograniczenie liczby administracyjnych kroków potrzebnych do rzeczywistej naprawy, bez ukrywania historii i budżetu.
