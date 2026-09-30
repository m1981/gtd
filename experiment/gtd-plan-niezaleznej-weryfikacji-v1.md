# GTD — plan pierwszej niezależnej weryfikacji

Data: 2026-09-15. Status: **specyfikacja następnego kroku, bez wyniku wykonania i bez wyboru narzędzia**. Powiązane materiały: [polityka administracji](gtd-polityka-administracji-v1.md), [U1–U7](gtd-ustalenia-v1-2026-09-15.md), [W1–W8](gtd-kontrakt-wlasnosci-v0-2.md).

## Cel i granica

Pierwsze sprawdzenie ma niezależnie zakodować i zbadać bezpieczeństwo **jednej sprawy z wieloma przyczynami oraz wybierania spraw z kolejki**. Jest to uzgodniony fragment U1/U4/U6/U7, który nie wymaga przyjęcia P1–P3 ani parametrów minutowych.

Nie jest to dowód całego procesu. W szczególności nie obejmuje wykonania Q przed D, prawdziwości dowodów sukcesu, planowania dostępności, ograniczeń prób i opóźnienia efektów. Pełną poprawność odpowiedzi U5 reprezentuje jawny predykat wejściowy; sprawdzenie kolejki nie dowodzi poprawności samego predykatu.

## Wymagana niezależność

Nowy zapis przejść powstaje z U1–U7, a nie przez import lub dziedziczenie `check_model*.py`. Nie używa obecnego `resolve`, `monitor`, `check_transition`, `admin_feasible` ani ich wyników jako orakla. Istniejące ślady mogą posłużyć do porównania znaczenia zdarzeń po wykonaniu nowej specyfikacji.

Następna iteracja powinna wybrać i uruchomić odrębny model checker. W raporcie musi podać nazwę i wersję narzędzia, polecenie, konfigurację, założenia oraz rzeczywisty wynik. Sam niezależnie napisany skrypt lub ponowne uruchomienie obecnych asercji nie zamyka tego wymagania. Nie ma dotąd wyniku TLC ani wyboru innego narzędzia.

## Abstrakcyjny stan i zdarzenia

| Element | Zakres pierwszej próby |
| --- | --- |
| Sprawy | Dwa cele i osobny identyfikator sprawy globalnej; najwyżej jedna otwarta sprawa na właściciela. Zamknięte sprawy zachowane. |
| Przyczyny | Niezmienne identyfikatory, czas powstania i termin. Wiele przyczyn w sprawie; nowa przyczyna może mieć wcześniejszy termin. |
| Czas | Dyskretny, monotoniczny, ograniczony parametrem próby. Osobny krok upływu czasu. |
| Obsługa | Informacja, czy w danym kroku dostępny jest ADMIN; użytkownik wybiera dowolną otwartą sprawę. |
| Odpowiedź | Zestaw pokrytych przyczyn i jawny predykat kompletności pozostałej treści. Dla celu etykieta jednego z czterech wyników. |
| Historia | Utworzenia, dopisania przyczyn, obsługi, zamknięcia i naruszenia; bez usuwania wcześniejszych wpisów. |
| Przypomnienie | Osobna data, niezależna od terminu przyczyny. |
| Rekomendacja | Najwcześniejszy termin, potem starsza sprawa; stabilny techniczny remis według identyfikatora jest jawnym założeniem. |

Zdarzenia do eksploracji: pojawienie się przyczyny, upływ czasu, przypomnienie, brak odpowiedzi oraz próba pełnego rozstrzygnięcia wybranej sprawy. Należy także dopuścić nową przyczynę tego samego celu po zamknięciu wcześniejszej sprawy. Kolejność zdarzeń w tym samym czasie ma być jawna; uwzględnić oba porządki pojawienia się przyczyny i odpowiedzi, zamiast z góry usuwać jeden z nich.

Proponowana pierwsza konfiguracja: dwa cele, do trzech przyczyn na właściciela w całym przebiegu, czas 0–4 i limit 8 przejść. To granice próby, nie parametry produktu. Raport ma podać rzeczywiście użyte granice, a wyczerpanie limitu odróżnić od stanu bez dozwolonych przejść. Po pierwszym wyniku rozszerzać tylko wymiar uzasadniony luką lub kontrprzykładem.

## Własności do sprawdzenia

| ID | Warunek | Źródło |
| --- | --- | --- |
| N1 | Najwyżej jedna otwarta sprawa danego właściciela; globalna nie jest sprawą celu. | U1/U4. |
| N2 | Dopisanie przyczyny nie zmienia terminów już istniejących przyczyn ani nie opóźnia minimum terminu sprawy. | U4. |
| N3 | Zamknięcie wymaga pełnego pokrycia aktualnych przyczyn i prawdziwego predykatu kompletności odpowiedzi. | U4/U5, z jawną abstrakcją treści U5. |
| N4 | Każde zwykłe zamknięcie zachodzi w dostępnym ADMIN i ma jedną jednostkę obsługi tej sprawy w tym kroku. Brak częściowego kredytu. | U6. |
| N5 | Wybór późniejszej sprawy może ją rozstrzygnąć; nie zamyka ani nie przesuwa terminu wcześniejszej. | U7. |
| N6 | Przypomnienie i brak odpowiedzi nie zmieniają zobowiązania, terminu ani zamknięcia. | U7. |
| N7 | Po przekroczeniu terminu otwartej przyczyny powstaje zapis naruszenia; późniejsze zamknięcie go nie usuwa. | U4/U7/W1/W7. |
| N8 | Zamknięte sprawy i ich przyczyny nie są nadpisywane; późniejsza potrzeba decyzji ma nową sprawę. | U1/U4/W1. |

Koszt nieudanej próby pozostaje poza pierwszą tezą N4: weryfikujemy konieczny koszt skutecznego zwykłego zamknięcia. Nie wyprowadzamy z tego wyniku, że odrzucona odpowiedź jest darmowa albo płatna. Pakiety v0.10 są wyłączone z tej specyfikacji i nie mogą odziedziczyć jej wyniku.

## Przypadki pozytywne i kontrprzykłady

Wynik musi zawierać osiągalne ślady: poprawnego zamknięcia, obsługi późniejszej sprawy, pozostawienia starszej jako zaległej, dopisania wcześniejszej przyczyny oraz ponownego otwarcia sprawy tego samego celu. Bez tego własności mogłyby przejść tylko dlatego, że model zabrania wszystkich rozstrzygnięć.

Wymagane mutacje: przypomnienie przesuwa termin; odpowiedź pomija nową przyczynę; zamknięcie bez ADMIN; wybór późniejszej sprawy zamyka rekomendowaną; późna odpowiedź usuwa naruszenie. Dla każdej pokazać wykrytą własność oraz odtwarzalny ślad. Mutacje oceniają czułość własności, nie stanowią dowodu niezależności.

Nie przyjmujemy założenia, że człowiek ostatecznie odpowie. Przebieg bez odpowiedzi jest dozwolony, z widocznymi naruszeniami. Należy unikać założenia sprawiedliwości, które wykluczałoby właśnie ten realistyczny przypadek.

## Kryterium ukończenia następnej iteracji

1. Odrębna specyfikacja oraz jej powiązanie z N1–N8 i U1–U7.
2. Uruchomiony odrębny model checker, zachowana konfiguracja i log wyniku.
3. Ślady nietrywialnych poprawnych zachowań i wykrycie zadeklarowanych mutacji.
4. Raport porównujący semantykę z obecnym modelem i jawnie wyliczający pominięte własności.
5. Aktualizacja roadmapy bez ogłaszania całej bramki produktu zakończoną.

Ten krok można wykonać, gdy decyzje P1–P3 nadal są otwarte. Ich późniejszy wybór wymaga osobnej walidacji odpowiednich rozszerzeń, a nie zmiany etykiety na już istniejącym wyniku.
