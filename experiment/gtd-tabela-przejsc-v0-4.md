# GTD z celami — stany i przejścia v0.4

Data: 2026-09-14. Podstawa: kontrakt v0.2, tabela v0.3 i rekomendacje D1–D5.

Status: zakres produktu zatwierdzony; D1–D5 wykorzystane jako robocze założenia próby. Tabela opisuje docelowy proces v1. Model wykonany w tej iteracji sprawdza jego wydzielony fragment; zakres pokrycia znajduje się na końcu.

## 1. Stan systemu

Stan celu, stan przydziału, rezerwacje, decyzje i naruszenia pozostają odrębne.

| Składnik | Zawartość |
| --- | --- |
| Cel | Identyfikator, wersja, kryterium osiągnięcia i postępu, następne działanie, status, ostatnia rzeczywista praca i ostatni potwierdzony efekt. |
| Status celu | NOWY, GOTOWY, UZUPEŁNIENIE, BLOKADA, ZAWIESZONY, OSIĄGNIĘTY, PORZUCONY. GOTOWY, UZUPEŁNIENIE i BLOKADA są aktywne. |
| Przydział | Własny identyfikator, cel i wersja, Q, wykonana część, D, status OTWARTY/WYKONANY/ODWOŁANY. Po pełnym wykonaniu powstaje następny przydział, jeżeli zobowiązanie pozostaje aktywne. |
| Plan | Powtarzalny przydział slotów do celów, obsługi systemu, bufora i wolnego czasu; wersja planu oraz chwila jej wejścia w życie. |
| Blokada | Przyczyna, początek, warunek usunięcia, najbliższa reakcja i granica B; dawne blokady pozostają w historii. |
| Decyzja | Powód, powiązany cel lub konflikt globalny, termin R, wynik i stan otwarta/zamknięta. |
| Historia | Fakty, wersje i korekty oraz identyfikowane naruszenia. Osiągnięcie, anulowanie i późne wykonanie nie usuwają wcześniejszych wpisów. |

## 2. Czas i konkretny warunek zmiany planu

Docelowe ustawienia robocze: slot 30 minut, T = 336 slotów (7 × 24 godziny), Q jako dodatnia liczba slotów. W małym modelu T wynosi 5 lub 6 abstrakcyjnych slotów; to oddzielna, ograniczona konfiguracja, nie udowodniona redukcja kalendarza produkcyjnego.

Na potrzeby modelu zapisujemy:

- `age[g]`: liczba zakończonych slotów od aktywacji lub od ostatniej pełnej porcji Q;
- `partial[g]`: wykonana część bieżącej porcji Q;
- `phase`: pozycja w powtarzalnym planie;
- `owner[k]`: właściciel slotu w proponowanym planie.

Zmianę planu dla gotowych, nieprzeterminowanych zobowiązań dopuszczamy tylko wtedy, gdy jednocześnie:

1. Nie nakładają się rezerwacje jednego wykonawcy i zachowany jest czas administracyjny oraz bufor.
2. W każdym pełnym cyklu każdy aktywny cel ma co najmniej Q własnych slotów.
3. Dla każdego otwartego, wykonalnego przydziału, do jego dotychczasowego D, pozostaje co najmniej `Q[g] - partial[g]` chronionych slotów. W modelu liczymy wystąpienia celu w następnych `T - age[g]` slotach, zaczynając od bieżącej fazy. Nie zakładamy pomocy z bufora.
4. Zmiana jest jawną operacją planowania, a nie skutkiem pojawienia się pilniejszego zadania.

Punkt 3 jest istotnym doprecyzowaniem v0.3. Kontrola samej sumy tygodniowej nie chroni terminu już otwartego przydziału.

Istniejącego spóźnienia nie można usunąć przez udawanie, że nowy plan zmieści się w przeszłym D. Rozwiązanie takiego konfliktu wymaga rozliczenia starego zobowiązania i jawnego ustalenia dalszego. Do tego czasu rezerwacje niedotkniętych celów pozostają w mocy. Szczegółowy algorytm przeplanowania wielu spóźnionych lub zablokowanych celów nie był sprawdzony w tej iteracji.

## 3. Cykl życia celu

| ID | Zdarzenie | Przejście | Warunek i obowiązkowy skutek |
| --- | --- | --- | --- |
| C01 | Zarejestrowanie celu | brak → NOWY | Nadaj identyfikator i zapisz pierwszą wersję rezultatu. |
| C02 | Aktywacja lub wznowienie | NOWY/ZAWIESZONY → GOTOWY | Komplet kryteriów i parametrów, wykonalne działanie i rzeczywiste sloty. Przy nowym celu zachowaj rezerwacje istniejących celów. Utwórz przydział z D nie późniejszym niż chwila aktywacji + T. Wznowienie nie usuwa historii poprzedniego zobowiązania. |
| C03 | Zawieszenie | aktywny → ZAWIESZONY | Jawna decyzja, powód i termin/warunek powrotu. Rozlicz niewykonane przydziały jako odwołane od chwili decyzji; zwolnij przyszłe prawa do czasu. Zachowaj spóźnienia, które już wystąpiły. |
| C04 | Porzucenie | niezakończony → PORZUCONY | Jawna decyzja kończąca zobowiązanie. Odwołaj niewykonaną część i zwolnij przyszłe rezerwacje bez usuwania historii. |
| C05 | Potwierdzenie rezultatu | aktywny/ZAWIESZONY → OSIĄGNIĘTY | Użytkownik potwierdza dowód właściwej wersji kryterium. Rozlicz pozostałe zobowiązania i zwolnij przyszły czas. |
| C06 | Zmiana zakresu | aktywny → UZUPEŁNIENIE; NOWY/ZAWIESZONY bez zmiany statusu | Zachowaj poprzednią wersję; zapisz nową i los starych przydziałów. Ponownie oceń plan. Zmniejszenie zakresu nie jest wykonaniem starej wersji celu. |

## 4. Praca, kontynuacja i blokady

| ID | Zdarzenie | Przejście | Warunek i obowiązkowy skutek |
| --- | --- | --- | --- |
| P01 | Wykonanie pracy | GOTOWY → GOTOWY/UZUPEŁNIENIE | Właściciel zarezerwowanego slotu ma pierwszeństwo. Zapisz faktyczną pracę i wynik; jedna jednostka pracy zasila jeden przydział. Częściowe wykonanie zwiększa partial, nie odnawia D. Brak znanej kontynuacji otwiera UZUPEŁNIENIE z terminem R. |
| P02 | Pełna porcja Q | status celu bez automatycznej zmiany | Zamknij przydział jako WYKONANY, z zachowaniem ewentualnego spóźnienia. Jeżeli cel pozostaje aktywny, utwórz następny przydział: D nie później niż chwila zakończenia Q + T. Nie usuwaj jego przyszłych rezerwacji. |
| P03 | Koniec projektu | aktywny → UZUPEŁNIENIE | Potwierdź wynik projektu i sprawdź rezultat celu oraz dalszą ścieżkę. Nie oznaczaj automatycznie osiągnięcia celu. |
| P04 | Ustalenie kontynuacji | UZUPEŁNIENIE → GOTOWY | Konkretne wykonalne działanie, aktualne kryterium i plan. Zamknij tylko rozstrzygniętą sprawę uzupełnienia. |
| P05 | Rozpoznanie blokady | GOTOWY/UZUPEŁNIENIE → BLOKADA | Zapisz przyczynę, początek, warunek wyjścia, termin reakcji i B. Nie przesuwaj automatycznie D ani nie usuwaj przyszłych rezerwacji. |
| P06 | Reakcja na blokadę | BLOKADA → BLOKADA | Zapisz działanie i wynik w budżecie obsługi. Przypomnienie nie zeruje początku blokady, braku postępu ani terminu wymaganej decyzji. |
| P07 | Usunięcie przeszkody | BLOKADA → UZUPEŁNIENIE | Potwierdź usunięcie blokady, zachowaj jej historię i sprawdź dalszą ścieżkę. To nie jest nowa aktywacja ani automatyczne odnowienie D. |
| P08 | Dowód postępu | bez automatycznej zmiany statusu | Użytkownik potwierdza obserwację zgodną z kryterium bieżącej wersji. Zapisz dowód i czas. Samo wykonanie Q nie potwierdza postępu. |
| P09 | Tymczasowe wykorzystanie pustego slotu | status właściciela bez zmiany | Gdy właściciel jest zablokowany, można obsłużyć inny gotowy cel w tym wystąpieniu slotu. Nie zmieniaj właściciela przyszłych wystąpień. Nie oznaczaj przydziału zablokowanego celu jako wykonanego. |

## 5. Budżet, konflikty i terminy

| ID | Zdarzenie | Warunek i obowiązkowy skutek |
| --- | --- | --- |
| Z01 | Nowe zobowiązanie | Przydziel nowe sloty bez zajmowania praw już aktywnych celów, administracji i bufora. Gdy występuje nierozwiązany konflikt pojemności, odmów aktywacji; nadal można zapisać NOWY cel. |
| Z02 | Zmiana planu | Zastosuj cztery warunki z sekcji 2. Sama dostateczna suma Q w cyklu nie uprawnia do zmiany. Niedopuszczalna propozycja nie zmienia aktualnego planu ani nie zatrzymuje zegara. |
| Z03 | Pilna sprawa | Może użyć bufora lub wolnego czasu. Zajęcie chronionego czasu wymaga osobnej jawnej decyzji o zobowiązaniach. Fakt rzeczywistego odstępstwa od planu można zapisać; jego skutki pozostają widoczne. |
| Z04 | Spadek dostępności | Zapisz zewnętrzny fakt i konflikt. Zachowaj wykonalne rezerwacje pozostałych celów, wstrzymaj nowe zobowiązania, otwórz decyzję z terminem R. Nie zatrzymuj upływu czasu. |
| Z05 | Zmiana zobowiązania | Użytkownik wybiera dodatkowy czas, nowe Q, nowy termin albo zawieszenie. Zapisz rozliczenie starego przydziału i nowe zobowiązanie od określonej chwili; nie nadpisuj przeszłości. |
| K01 | Upływ D bez pełnego Q | Zapisz naruszenie raz dla identyfikatora przydziału i jego terminu. Zachowaj pozostałą pracę oraz przyczynę. Otwórz decyzję z terminem R. |
| K02 | Upływ terminu uzupełnienia | Zapisz naruszenie; pozostaw sprawę otwartą. Nie zamykaj automatycznie celu ani problemu. |
| K03 | Upływ granicy B | Otwórz decyzję z terminem R: obejście, jawnie określona dalsza próba, zawieszenie lub porzucenie. Samo przypomnienie nie zamyka decyzji. |
| K04 | Upływ E bez efektu | Otwórz ocenę strategii z terminem R. GOTOWY przechodzi do UZUPEŁNIENIA; istniejąca BLOKADA pozostaje widoczna. Nowa próba nie usuwa historii braku efektu. |
| K05 | Przegląd zawieszonego celu | Otwórz sprawę rozpatrzenia; wznowienie wymaga C02. Brak reakcji nie oznacza zgody na nowy status. |
| K06 | Rozstrzygnięcie | Zapisz podstawę i decyzję użytkownika, wykonaj odpowiednie C/P/Z, zamknij wyłącznie rozstrzygniętą sprawę. |
| K07 | Upływ terminu decyzji | Zapisz naruszenie; sprawa pozostaje otwarta. Nie blokuj z tego powodu całej pracy nad pozostałymi celami. |

## 6. Jeden krok czasu

1. Zapisz ograniczoną porcję zdarzeń na początku slotu: decyzje planistyczne i fakty o gotowości/dostępności. W sprawdzonym modelu planera dopuszczamy najwyżej jedną zmianę planu na slot.
2. Wykonaj pracę wynikającą z rezerwacji lub zapisz, że nie została wykonana. Samo przekazanie slotu do planu nie jest wykonaniem Q.
3. Przesuń zegar do końca slotu. Zapisz wykonanie i rozlicz ewentualne pełne Q.
4. Sprawdź terminy na tej granicy czasu. Pełne Q ukończone dokładnie w D jest terminowe. Brak pełnego Q w D jest już niedotrzymaniem zobowiązania.
5. Zarejestruj konflikty i obowiązki reakcji. Kontynuuj następny slot również wtedy, gdy plan stał się niewykonalny — inaczej model mógłby ukrywać naruszenia przez zatrzymanie zegara.

Późne zgłoszenia i korekty rzeczywistej pracy oraz kolejność konkurujących zdarzeń o identycznym czasie wymagają jeszcze odrębnej specyfikacji. Nie są objęte wynikiem tej próby.

## 7. Co rzeczywiście sprawdzono

| Fragment | Rodzaj sprawdzenia |
| --- | --- |
| P01/P02, chronione rezerwacje, Z02 i pilna praca w wolnym czasie | Pełne przeszukanie osiągalnego grafu małego planera dla trzech konfiguracji. Analiza cykli bez pełnej porcji Q dla wybranego celu. |
| Początek w różnych fazach cyklu | Każda faza jako stan początkowy; nie jest to pełny model asynchronicznych aktywacji wszystkich celów. |
| C02/Z01 | Osobna kontrola sześciu propozycji planu przy dodaniu trzeciego celu; zachowanie istniejących rezerwacji i odrzucenie braku pojemności. |
| P05–P07/P09, K01/K03/K07, fragment C03/C02 i Z04 | 100 parametryzowanych scenariuszy. W tym modelu P07/P04 są scalone, ponieważ następne działanie jest z góry znane. |
| Projekty, kryteria i wersje celów, K04–K06, pełna kolejka decyzji | Niezweryfikowane automatycznie w tej iteracji. |

Tabela nie oznacza, że cała specyfikacja v1 przeszła model checking. Wyniki i kontrprzykłady znajdują się w raporcie oraz results.json.
