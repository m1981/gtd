# GTD — tabela przejść i semantyka modelu v0.6

Data: 2026-09-15. Podstawa: [zatwierdzone U1–U7](gtd-ustalenia-v1-2026-09-15.md) i [kontrakt W1–W8](gtd-kontrakt-wlasnosci-v0-2.md).

U1–U7 są zatwierdzone. Poniższe szczegóły wykonawcze opisują małą próbę weryfikacyjną. Nie stanowią zbiorczego zatwierdzenia D1–D5 ani parametrów produktu. [Tabela v0.5](gtd-tabela-przejsc-v0-5.md) pozostaje historycznym opisem poprzedniego modelu.

## 1. Stan i rozdzielenie pojęć

| Element | Reprezentacja w modelu |
| --- | --- |
| Cel | Stały identyfikator, status, wersja kryterium, projekt i działanie, daty pracy/postępu, początek blokady, termin B i E. |
| Przydział | Najwyżej jeden otwarty na cel; każdy aktywny cel ma jeden. Niezmienne Q, D, wersja i utworzenie. Wykonana część, stan i zakończenie pozostają w księdze. |
| Przyczyna decyzji | Niezmienny klucz zdarzenia, rodzaj, data utworzenia i własny termin obsługi. |
| Sprawa | Najwyżej jedna otwarta na cel i jedna osobna globalna. Zawiera wszystkie dopisane przyczyny, opcjonalną datę przypomnienia i kompletną odpowiedź zamykającą. |
| Termin sprawy | Minimum terminów jej przyczyn. Dopisanie przyczyny może go przyspieszyć, nigdy opóźnić. Pierwotne terminy przyczyn pozostają niezmienne. |
| Historia | Dopisywane fakty, praca z wynikiem, obsługa administracyjna, odpowiedzi i naruszenia identyfikowane osobno dla przydziałów i przyczyn. |

Sprawa nie posiada licznika częściowo wykonanego kosztu. Każda próba odpowiedzi odbywa się w jednym dostępnym slocie ADMIN. Przy rozstrzygnięciu wszystkie przyczyny są objęte jednym zapisem odpowiedzi.

## 2. Jawne doprecyzowania techniczne i granice próby

| ID | Założenie wykonawcze | Znaczenie / ograniczenie |
| --- | --- | --- |
| T01 | Zdarzenie zewnętrzne i kontrola na początku slotu; praca lub odpowiedź na końcu; następnie kontrola nowych przekroczeń. | Wykonanie dokładnie w D/R jest terminowe. Nie ma współbieżnej edycji w środku slotu ani późnego zgłoszenia faktów. |
| T02 | Identyczna przyczyna nie jest dopisywana ponownie, także po zamknięciu sprawy. Nowe zdarzenie ma nowy klucz. | Przekroczenie tego samego D nie generuje sprawy co slot. Nowy przydział, nowa próba strategii lub nowe żądanie decyzji mogą otworzyć kolejną sprawę o nowym ID. |
| T03 | Przyczyny pozostają w sprawie do jawnego rozstrzygnięcia całości, nawet jeśli świat lub wykonana praca usunęły część problemu. | Odpowiedź potwierdza też los wcześniejszych przyczyn. Nie usuwamy ich automatycznie ani nie odsuwamy przez to terminu sprawy. |
| T04 | Odpowiedź wymienia wszystkie klucze przyczyn i przechodzi walidację przed zmianą zobowiązań. | Niepełna lub nieaktualna odpowiedź nie zawiesza celu częściowo i nie zamyka części sprawy. Nowa przyczyna na początku obsługi może unieważnić wcześniej przygotowaną odpowiedź. |
| T05 | Odrzucona próba zajmuje bieżący slot ADMIN, bez kredytu na następną próbę. | To roboczy sposób rozliczania nieskutecznej próby, a nie dodatkowa akceptacja użytkownika. Przerwana obsługa w środku slotu pozostaje poza modelem. |
| T06 | Po rozstrzygnięciu na końcu slotu monitor może od razu otworzyć nową sprawę z nowego zdarzenia. | Nowa sprawa nie modyfikuje zamkniętej odpowiedzi. Test obejmuje ocenę strategii wymaganą dokładnie na tej granicy. |
| T07 | Kolejność domyślna: termin, utworzenie, ID. Użytkownik może wskazać dowolną otwartą sprawę. | Porządek EDF jest rekomendacją. Wykonalność kolejki oznacza istnienie planu terminowej obsługi, nie gwarancję przy dowolnych wyborach człowieka. |
| T08 | Do kontroli pojemności każda otwarta sprawa wnosi jeden slot. Dla kolejnych terminów porównujemy liczbę spraw z dostępnymi slotami ADMIN. | Jednostkowe koszty i wspólna dostępność pozwalają użyć kontroli prefiksów EDF. Przeterminowanych spraw nie uznajemy za wykonalne w przeszłym terminie. |
| T09 | Niedobór tworzy najwyżej jedną otwartą sprawę globalną. Jej obsługa również kosztuje jeden slot. | Nie ma nieskończonej rekurencji spraw „o braku czasu na sprawę”. Konflikt pozostaje do jawnej odpowiedzi, także po częściowej poprawie. |
| T10 | Testowy wariant odpowiedzi globalnej przywraca dostępność i przeznacza BUFFER na ADMIN za wyraźną zgodą człowieka. Zmiana jest atomowa i wymaga wykonalności pozostałej kolejki. | Jest to wariant próby, nie zatwierdzony kompletny katalog rozwiązań globalnego konfliktu. Przy utracie całej administracji potrzebny jest najpierw zewnętrzny fakt przywrócenia dostępności. |
| T11 | Przypomnienie ma osobną datę; przegląd zawsze obejmuje otwarte sprawy, również z przyszłym przypomnieniem. | Brak mechanizmu dostarczania powiadomień i kalendarza cyklicznych przeglądów. Sam odczyt/rejestracja widoku jest automatyczny; decyzje kosztują ADMIN. |

Konfiguracje: trzy początkowe cele, Q=(1,1,1) lub (2,1,1), T=5 lub 6 abstrakcyjnych slotów, jeden ADMIN i jeden BUFFER. Testy aktywacji dodają jeden FREE: T=6/7, możliwy czwarty cel z Q=1. R=6, B=3, E=100 poza scenariuszem strategii z E=4. Nie wykazano poprawności dla produkcyjnych 336 slotów ani dowolnych parametrów.

## 3. Przejścia celów i przydziałów

| Zdarzenie | Warunek | Skutek |
| --- | --- | --- |
| Wykonanie pracy | GOTOWY, dostępny slot właściciela, człowiek realizuje pracę | Jedna jednostka zasila jeden przydział; zapis działania/wyniku próby. Nie tworzy automatycznie postępu ani sukcesu. |
| Pełne Q | Zsumowana praca osiąga Q | Zamknij przydział jako wykonany, także późno; utwórz następny z D=teraz+T. Nie usuwaj rezerwacji ani wcześniejszych naruszeń. |
| Przekroczenie D | Otwarty przydział bez pełnego Q na granicy terminu | Dopisz naruszenie i przyczynę zaległości do sprawy celu. Nie naliczaj kolejnych Q za minione cykle. |
| Ostatni projekt ukończony | GOTOWY z projektem | Zapisz wynik projektu, przejdź do UZUPEŁNIENIA, dopisz przyczynę; bez automatycznego sukcesu. |
| Blokada | GOTOWY/UZUPEŁNIENIE | BLOKADA, warunek wyjścia i początek w historii. Nie zmieniaj D ani własności slotów. Po B dopisz przyczynę do tej samej sprawy celu. |
| Usunięcie przeszkody | BLOKADA | UZUPEŁNIENIE i przyczyna kontynuacji. Nie odnawiaj D ani aktywacji. |
| Postęp | Aktywny cel, deklarowany dowód | Oddzielny fakt wersji kryterium, data postępu i nowy E. Sam fakt nie zamyka już otwartej sprawy. |
| Przekroczenie E | Aktywny cel bez efektu do końca próby | Dopisz przyczynę strategii; GOTOWY przechodzi do UZUPEŁNIENIA, BLOKADA pozostaje widoczna. |
| Pożyczenie slotu | Właściciel zablokowany, dostępny slot | Może pracować inny gotowy cel; przyszła własność pozostaje bez zmian. |
| Aktywacja nowego celu | Brak konfliktu i dostępny FREE | Przydziel wyłącznie FREE, utwórz nowy cel i przydział z D=teraz+T. Istniejące prawa do czasu pozostają. W tej próbie nowy cel ma Q=1. |
| Przeplanowanie | Wszystkie cele GOTOWE, bez konfliktu i zaległych przydziałów | Zachowaj sumy Q, ADMIN/BUFFER i liczbę rezerwacji do starych D. Odrzucenie nie zmienia planu i nie zatrzymuje kolejnego kroku czasu. |

## 4. Cztery odpowiedzi dla sprawy celu

Każda wymaga kompletnego pokrycia przyczyn i jednego dostępnego ADMIN. Odpowiedź niedopuszczalna pozostawia zobowiązanie i sprawę bez częściowych zmian.

| Wynik | Sprawdzane warunki i skutki |
| --- | --- |
| Kontynuuję | Działanie, dostępne własne sloty, wystarczająca porcja do D. Dla już przeterminowanego przydziału wymagana jawna zgoda na późne wykonanie; zapisujemy najbliższe planowane pełne Q bez zmiany D. Gdy przyczyną jest strategia, wymagamy podstawy, warunku zakończenia i ograniczonego czasu próby. Ustanów GOTOWY i zamknij całą sprawę. |
| Zawieszam | Powód i przyszły przegląd. Odwołaj niewykonaną część, zwolnij rezerwacje, ustaw ZAWIESZONY i zamknij całą sprawę; zachowaj naruszenia. |
| Porzucam | Jawny powód zakończenia zobowiązania. Odwołaj niewykonaną część, zwolnij rezerwacje, ustaw PORZUCONY i zamknij całą sprawę. |
| Cel osiągnięty | Niepusty dowód właściwej wersji kryterium. Zapisz sukces, odwołaj pozostałą pracę, zwolnij rezerwacje, ustaw OSIĄGNIĘTY i zamknij całą sprawę. |

Model nie przyjmuje „Kontynuuję” przy nadal trwającej blokadzie. Czekanie lub przypomnienie nie zamyka sprawy; można ją pominąć, zawiesić/porzucić zobowiązanie, potwierdzić sukces albo po faktycznym odblokowaniu ustalić kontynuację. Pełny wariant jawnego odnawiania ograniczonego oczekiwania z W5 pozostaje poza v0.6; nie został zakazany w polityce produktu.

## 5. Co blokuje otwarta sprawa

| Stan / przyczyna | Niedopuszczalne działanie | Co nadal może postępować |
| --- | --- | --- |
| Brak ustalonej ścieżki, UZUPEŁNIENIE | Wykonywanie celu jako GOTOWEGO bez ustalenia działania i planu | Obsługa jego sprawy lub innych spraw; praca innych gotowych celów. |
| Trwająca BLOKADA | Praca wymagająca usunięcia przeszkody i zwykłe potwierdzenie gotowości | Inne sprawy i cele, decyzja o zakończeniu/zawieszeniu zobowiązania. |
| Sama zaległość lub prośba o decyzję przy GOTOWYM celu | Brak automatycznego zakazu wykonywania znanego działania | Rzeczywista praca może rozliczyć zaległość; sprawa nadal wymaga odpowiedzi. |
| Globalny konflikt pojemności | Przyjęcie nowego zobowiązania; zmiana planu w uproszczonym planowaniu v0.6 | Praca w dostępnych rezerwacjach, wybór dowolnej sprawy, usuwanie przyczyn konfliktu. |
| Upłynął termin sprawy lub ustawiono przypomnienie | Brak dodatkowej blokady niezależnych działań | Przegląd nadal pokazuje zaległość; można obsłużyć inną sprawę. |

Ostatnie ograniczenie przeplanowania jest ograniczeniem zakresu algorytmu modelu. U7 nie zatwierdza globalnego zakazu wszystkich możliwych napraw planu.

## 6. Granice

Nie wykonano pełnej zmiany zakresu, wznowienia, wielu projektów na cel, korekt faktów, trwałego zapisu, odtwarzania po awarii, kalendarza ani mechanizmu powiadomień. Dokładne mechanizmy produktu dla nieudanej/przerwanej obsługi, odnawiania blokady i odpowiedzi globalnych wymagają dalszej specyfikacji. Wyniki i pokrycie: [raport v0.6](gtd-raport-weryfikacji-v0-6.md).
