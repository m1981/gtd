# GTD — raport weryfikacji v0.10

Data: 2026-09-15. **Wykonano model jednego pakietu naprawiającego globalną pojemność i rozstrzygającego sprawę celu.** Dwa sloty ADMIN opłacają dwie sprawy; zmiany zobowiązań wchodzą w życie razem. To iteracja modelu weryfikacyjnego, nie rdzeń aplikacji.

## Pochodzenie i odtworzenie

Punktem wyjścia jest v0.9 z commita `7d8abd7`. Odtworzono pełny wynik v0.9 w osobnym pliku i porównano struktury JSON: identyczne. Wcześniejsze źródła i wyniki pozostały bez zmian. Nowy moduł dziedziczy wcześniejszy silnik; [instrukcja](README-v0-10.md) podaje uruchomienie i reprodukcję błędu. Wynik zapisuje skróty SHA-256 siedmiu źródeł.

## Wynik sprawdzeń

| Sprawdzenie | Wynik | Rzeczywisty zakres |
| --- | --- | --- |
| Nowe scenariusze | 121 przeszło | 11 rodzajów × wszystkie fazy T=5 i T=6, dla Q=(1,1,1) i Q=(2,1,1). |
| Regresja na Model v0.10 | 620 przeszło | 169 ciał scenariuszy v0.6, 143 v0.7, 143 v0.8 oraz 165 v0.9, wykonanych na nowej klasie. |
| Drzewo wyborów naprawy | 405 przebiegów końcowych, 1815 przejść slotowych | Stałe przygotowanie zawieszonego celu i zaległych spraw, pięć początkowych faz, trzy rundy wyborów. Bez deduplikacji stanów. |
| Nietrywialność drzewa | 60 krawędzi z zakończeniem, 120 z przerwaniem | Naprawa zarówno skutecznie kończy się, jak i jest odrzucana; nie jest to liczba unikalnych stanów. |
| Przypadki graniczne | 5 przeszło | Przypomnienie, powtórne zakończenie, utrata ADMIN, anulowanie i nowa próba, niepowiązana zaległa sprawa. Pełne ślady w JSON. |
| Mutacje | 5 wykrytych | Celowe naruszenia atomowości, historii, terminów i aktualności propozycji. |

Scenariusze obejmują wznowienie, zawieszenie, porzucenie, osiągnięcie, niepełną odpowiedź, kontynuację mimo przeszkody, anulowanie, nową przyczynę, zmianę dostępności, oczekiwanie bez zakończenia i brak pełnego pokrycia sprawy globalnej.

Drzewo wybiera brak obsługi; przygotowanie jednego z czterech wyników, gdy istnieją obie sprawy; a przy przygotowanym pakiecie zakończenie, anulowanie lub dodanie pilnej przyczyny. Przejścia do najbliższego ADMIN także wchodzą do liczby 1815 kroków. To zadeklarowane wybory po stałym przygotowaniu, nie eksploracja wszystkich zdarzeń i historii.

Regresja ponownie wykorzystuje stare ciała scenariuszy z nową klasą modelu. Nie jest niezależnym sprawdzeniem ani ponownym wykonaniem wszystkich wcześniejszych drzew.

## Konkretne zachowania

W scenariuszu `resume`, faza 0, Q=(1,1,1), przygotowanie kończy się w t=24, a naprawa w t=29. Pierwszy slot nie zamyka żadnej sprawy. W t=29 obie sprawy zamykają się razem i ten sam cel staje się gotowy, bez dodatkowego cyklu zawieszenia. Stare przydziały i naruszenia pozostają; kolejne T slotów sprawdza dalszą pracę.

Gdy odpowiedź każe kontynuować mimo trwałej blokady, końcowa próba jest odrzucona. Nie pozostawia po sobie przywróconej dostępności. Gdy między etapami zmieni się istotny stan, propozycja zostaje przerwana. Samo przypomnienie nie unieważnia propozycji i nie przesuwa terminu sprawy.

Przypadek anulowania i nowej próby wymaga trzech rzeczywistych płatności: jednej utraconej oraz dwóch za nowy pakiet. Potwierdzenie rozliczenia pierwszej płatności przy zamknięciu nie jest dodatkowym kosztem. Szczegóły reprezentacji oraz dostosowania wcześniejszego strażnika wznowienia opisuje [tabela przejść](gtd-tabela-przejsc-v0-10.md).

Przypadek z trzecią, niepowiązaną i zaległą sprawą odrzuca pakiet, jeśli pozostała kolejka nadal jest niewykonalna. Nie zamyka tej sprawy w ramach dwóch opłaconych odpowiedzi. Nie dowodzi to istnienia ścieżki naprawy dla każdej kolejki.

Podczas dodawania przypadku utraty ADMIN ujawniono zbyt szeroką asercję atomowości: porównywała cały stan także wtedy, gdy odpowiedź nie mogła być obsłużona, a inny cel wykonywał zwykłą pracę. Poprawiono zakres kontroli na rzeczywistą obsługę odpowiedzi. Brak możliwości obsługi nie zatrzymuje pracy innych celów. Końcowy pełny zestaw przeszedł po tej poprawce.

## Mutacje

| Celowy błąd | Wykryta własność | Długość śladu |
| --- | --- | ---: |
| Przygotowanie przedwcześnie przywraca pojemność | `no_partial_repair_effects` | 19 |
| Nieudane zakończenie zmienia pojemność | `no_partial_repair_effects` | 24 |
| Naprawa usuwa wcześniejsze naruszenia | `append_only_breaches` | 24 |
| Naprawa przepisuje terminy przyczyn | `immutable_cause_deadlines` | 24 |
| Pominięcie unieważnienia nieaktualnej propozycji | `prepared_snapshot_is_current` | 20 |

JSON zawiera parametry i pełne ślady kontrprzykładów. Mutacje sprawdzają czułość wybranych asercji; wspólny silnik nadal może zawierać błędy niewykryte tym zestawem.

## Znaczenie dla W1–W8 i granice

W1/W4: zachowano historie, stare przydziały i D. W2/W5: naprawa pojemności nie uprawnia do kontynuacji mimo przeszkody. W3/W7: dwie rzeczywiste płatności, dwie pełne odpowiedzi i sprawdzenie pozostałej kolejki. W6/W8: obowiązują wcześniejsze walidacje strategii, wersji kryterium i dowodu sukcesu; pakiet ich nie zastępuje. Są to wyniki ograniczonych sprawdzeń, nie dowody wszystkich W1–W8.

Protokół przygotowania/zakończenia i koszt nieudanej próby są jawnymi założeniami modelu, nie nową akceptacją reguł produktu. Przywrócenie dostępności pozostaje symbolicznym potwierdzeniem. Konserwatywne porównanie danych może przerwać propozycję również wskutek normalnej pracy celu między płatnościami; nie wprowadzono blokady pracy w celu zagwarantowania zakończenia.

Zakres obejmuje jedną sprawę globalną i jedną lokalną. Nie obejmuje dowolnej zmiany Q, naprawy wielu celów, połączenia z edycją zakresu ani pełnego prognozowania przyszłych spraw. Nie ma trwałości transakcji, restartu, korekt faktów ani interfejsu. Nie uruchomiono TLC ani innego niezależnego model checkera; nie ma pełnego grafu ani dowodu dla 336 slotów.

**Następny krok:** domknąć etap 2 poprzez konkretną tabelę polityki kosztów nieudanej/przerwanej obsługi i zakresu operacji łączonych, wskazując osobno reguły zaakceptowane oraz warianty próby. Na tej podstawie ograniczyć zakres v1 i przygotować niezależną weryfikację kluczowych własności z etapu 3. Samo dodawanie scenariuszy nie zamyka bramki do produktu.
