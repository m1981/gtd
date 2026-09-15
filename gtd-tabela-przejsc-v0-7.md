# GTD — zawieszenie, przegląd i wznowienie v0.7

Data: 2026-09-15. Rozszerzenie [tabeli v0.6](gtd-tabela-przejsc-v0-6.md) zgodne z [U1–U7](gtd-ustalenia-v1-2026-09-15.md) oraz W1–W8. Reguły pozostałych przejść v0.6 zachowano. Zlecenie użytkownika „wykonaj zgodnie i rzetelnie” dotyczyło zaproponowanego cyklu zawieszenie → przegląd → wznowienie tego samego celu.

Nie zmieniono kodu i wyników wcześniejszych iteracji. Wykonywalnym rozszerzeniem jest `check_model_v0_7.py`, korzystający z silnika v0.6.

## Stan zawieszenia

Każde zawieszenie ma osobny rekord: identyfikator, ten sam cel, chwila rozpoczęcia, termin przeglądu, informacja o nierozwiązanej zależności w chwili zawieszenia oraz ewentualne zakończenie i jego wynik. Powód i odpowiedź użytkownika pozostają w historii decyzji. Dane początkowe rekordu są niezmienne; ponowne zawieszenie tworzy nowy rekord zamiast edycji dawnego terminu.

Zawieszony cel jest widoczny w przeglądzie statusów i w wykazie zawieszeń. Nie ma otwartego przydziału ani praw do slotów pracy. Dawne przydziały i ich wykonane części pozostają w księdze. Po wznowieniu zachowujemy identyfikator celu, wersję kryterium, daty rzeczywistej pracy i postępu oraz historię blokady.

## Przejścia

| Zdarzenie / odpowiedź | Warunek | Skutek |
| --- | --- | --- |
| Zawieszam aktywny cel | Pełna odpowiedź z powodem i przyszłym przeglądem, jeden ADMIN | Odwołaj niewykonaną część, zwolnij rezerwacje, zamknij sprawę, utwórz rekord zawieszenia. Dawne naruszenia pozostają. |
| Nadszedł przegląd | Zawieszenie nadal trwa | Dopisz przyczynę `suspension_review` do jednej sprawy celu. Nie aktywuj celu i nie twórz przydziału. |
| Człowiek nie odpowiada | Sprawa pozostaje otwarta | Zegar działa dalej; po terminie reakcji zapisujemy naruszenie przyczyny. Cel nadal jest zawieszony i widoczny. |
| Przypomnienie / oczekiwanie | Otwarta sprawa | Osobna data przypomnienia; bez zmiany daty zawieszenia, przeglądu, terminu odpowiedzi i statusu. |
| Wcześniejszy przegląd na żądanie | Użytkownik otwiera sprawę przed zaplanowanym przeglądem | Można ją rozstrzygnąć wcześniej. Samo żądanie nie wznawia celu. |
| Kontynuuję zawieszony cel | Pełna odpowiedź, działanie, właściwa wersja kryterium, potwierdzona gotowość zależności, brak globalnego konfliktu i wystarczająca pojemność | W jednym ADMIN atomowo zamknij zawieszenie i sprawę, przydziel wolne sloty, ustaw GOTOWY, utwórz nowy przydział dla tego samego celu. |
| Brak warunków wznowienia | Brak działania, gotowości zależności, wolnych slotów lub rozwiązania konfliktu | Odrzuć odpowiedź bez częściowej zmiany statusu, planu czy przydziału. Sprawa pozostaje otwarta; slot próby jest zużyty zgodnie z roboczą regułą v0.6. |
| Zawieszam ponownie | Pełna odpowiedź, powód i nowy termin przeglądu | Zamknij poprzednie zawieszenie i sprawę, utwórz nowy rekord zawieszenia. Nie twórz pracy ani nie usuwaj naruszenia poprzedniego przeglądu. |
| Porzucam / cel osiągnięty | Pełna odpowiedź; odpowiednio powód albo dowód właściwej wersji | Zakończ zawieszenie i sprawę. Cel przechodzi do właściwego statusu końcowego, bez ponownego przydzielania pracy. |

## Kontrola pojemności przy wznowieniu

1. Nierozwiązana globalna sprawa pojemności uniemożliwia wznowienie, tak jak przyjęcie nowego zobowiązania. Odtwarzana jest obietnica pracy tego samego celu, nie jego tożsamość.
2. W tej próbie wymagana jest deklarowana dostępność i wykonalność pozostałej kolejki. Obsługiwaną sprawę wyłączamy z przyszłego popytu na ADMIN, bo bieżący slot właśnie ją opłaca. Pozostałych spraw nie wyłączamy.
3. Można zająć wyłącznie dostępne FREE, w liczbie co najmniej Q celu. Nie odbieramy slotów innym celom, ADMIN ani buforowi. Nie gwarantujemy odzyskania tych samych slotów co przed zawieszeniem.
4. Nowy przydział ma Q dotychczasowego celu, wykonaną część 0 i D = chwila wznowienia + T. Pełny cykl zawiera jego Q zarezerwowanych slotów, więc pierwszy przydział mieści się przed D przy wykonaniu planu.
5. Stary przydział pozostaje odwołany; jego wykonanej części nie zaliczamy ponownie. Nie zmieniamy dawnego D i nie usuwamy spóźnienia.

Model nie szuka pełnego nowego planu przy zajętych slotach. Zwolniony czas mógł zostać przyznany innym zobowiązaniom; wtedy wznowienie jest odrzucone. To ograniczenie algorytmu, a nie uprawnienie systemu do automatycznego zawieszania innych celów.

## Jawne założenia techniczne

| ID | Założenie próby | Granica akceptacji |
| --- | --- | --- |
| S01 | W terminie przeglądu automatycznie powstaje przyczyna, z terminem odpowiedzi `review_at + R`. | Użytkownik zatwierdził termin przeglądu; odróżnienie początku przeglądu od końca czasu reakcji jest jawną interpretacją K05/K07, nie odrębną decyzją użytkownika o wartości R. |
| S02 | Przegląd na żądanie może nastąpić przed planowaną datą. | Doprecyzowanie wykonawcze: wznowienie nadal wymaga pełnej odpowiedzi i ADMIN. |
| S03 | Wznowienie jest wynikiem „Kontynuuję” dla ZAWIESZONEGO celu. | Nie dodajemy piątego wyniku decyzji; stan wejściowy określa skutek. |
| S04 | Jeśli zawieszenie nastąpiło podczas blokady, wznowienie wymaga jawnego potwierdzenia gotowości zależności. | Symboliczna deklaracja człowieka. Nie weryfikujemy rzeczywistego usunięcia przeszkody. Kolejne zawieszenie nie usuwa tej wymaganej deklaracji. |
| S05 | Jeśli podczas zawieszenia upłynął termin oceny strategii, wznowienie wymaga podstawy, warunku końca i ograniczonego czasu nowej próby. | Zachowuje W6. Nie zeruje daty ostatniego postępu. Zmiana wersji kryterium pozostaje poza v0.7. |
| S06 | Wznowienie rozlicza jeden ADMIN atomowo; odpowiedź dokładnie w terminie jest terminowa. | Zachowana kolejność zdarzeń i robocze rozliczenie nieudanej próby z v0.6. |

Przypomnienie ani sam upływ daty nie zmieniają zobowiązania. Nowy termin przeglądu można przyjąć wyłącznie jako jawne ponowne zawieszenie z zachowaniem starego rekordu.

## Ograniczenia

Q=(1,1,1)/(2,1,1), T=5/6, R=6, standardowo E=100. Jeden przypadek bada wygaśnięcie strategii celu 0 przy E=8, z E=100 dla pozostałych celów. Horyzonty są skończone. Nie wykonano trwałego zapisu, korekt, pełnej zmiany zakresu, planowania dowolnych rezerwacji ani produkcyjnych parametrów. Szczegółowe wyniki: [raport v0.7](gtd-raport-weryfikacji-v0-7.md).
