# UC-01 Zachować myśl do późniejszego opracowania

Data: 2026-09-30. Wersja: 0.1. Status: pełny opis roboczy; niezaimplementowany. Podstawa: [katalog celów](01-actor-goals.md), [zakres](00-scope.md) i [słownik](../glossary.md).

## Cel i granica

Użytkownik zachowuje tekstową myśl bez konieczności jej opracowania. Sukcesem jest trwały wpis w inboxie, a nie decyzja o wykonaniu działania.

| Pole | Ustalenie |
| --- | --- |
| System | Osobisty asystent GTD, cała aplikacja. |
| Poziom | Cel użytkownika. |
| Aktor główny | Użytkownik. |
| Aktorzy wspierający | Brak. AI nie uczestniczy w przechwyceniu. |
| Priorytet i zakres | P1; SC-01, SC-15. |
| Wyzwalacz | Użytkownik chce zachować myśl i rozpoczyna wprowadzanie tekstu. |
| Warunek wstępny | Użytkownik ma dostęp do funkcji przechwycenia w działającej aplikacji. Dostępność trwałego zapisu nie jest założona — jego błąd obsługuje rozszerzenie. |
| Interes użytkownika | Nie stracić myśli, nie podejmować dodatkowych decyzji i wiedzieć, czy zapis się powiódł. |

Nie jest wymagany pusty inbox, zakończony przegląd, projekt, cel, termin, tag ani dostęp do AI.

## Gwarancje minimalne

- System nie zmienia wcześniej zapisanych spraw i nie tworzy zobowiązania z treści notatki.
- Nie potwierdza sukcesu bez trwałego zapisu. Rozróżnia potwierdzone niepowodzenie od nieznanego wyniku.
- Jedna operacja przechwycenia tworzy najwyżej jeden wpis, także przy ponowieniu.
- Przy błędzie obsłużonym w działającej aplikacji tekst pozostaje dostępny do poprawienia, skopiowania lub ponowienia.
- Przerwanie operacji nie pozostawia częściowo utworzonego wpisu w inboxie.

## Gwarancje sukcesu

- Istnieje dokładnie jeden nowy, nieopracowany wpis z własnym identyfikatorem, oryginalną treścią i czasem przechwycenia.
- Wpis jest dostępny w inboxie, również po zamknięciu i ponownym uruchomieniu aplikacji.
- Użytkownik otrzymuje jednoznaczne potwierdzenie zapisu i może zapisać kolejną myśl albo zakończyć korzystanie z aplikacji.
- Nie nadano automatycznie projektu, celu, terminu ani statusu wykonanego działania.

## Scenariusz główny

1. Użytkownik wprowadza tekst myśli.
2. Użytkownik zleca przechwycenie tego tekstu.
3. System sprawdza, czy tekst zawiera co najmniej jeden znak inny niż biały znak.
4. System trwale tworzy nieopracowany wpis z oryginalną treścią, identyfikatorem i czasem przechwycenia.
5. System potwierdza zapis i udostępnia wpis w inboxie. Nie wymaga przejścia do opracowania.

## Rozszerzenia

| Punkt | Warunek | Zachowanie i zakończenie |
| --- | --- | --- |
| 1a | Użytkownik rezygnuje przed zleceniem przechwycenia. | System nie tworzy wpisu ani nie deklaruje zapisu. Przypadek kończy się bez sukcesu. |
| 3a | Tekst jest pusty lub zawiera wyłącznie białe znaki. | System wskazuje, że potrzebna jest treść. Nie tworzy wpisu; użytkownik wraca do kroku 1 albo rezygnuje. |
| 4a | System stwierdza, że trwały zapis nie nastąpił. | Pokazuje niepowodzenie, zachowuje tekst w działającej aplikacji i pozwala ponowić tę samą operację lub zrezygnować. Nie pokazuje „zapisano”. |
| 4b | Nie można ustalić, czy zapis nastąpił, np. utracono odpowiedź. | Pokazuje nieznany wynik. Sprawdzenie lub ponowienie tej samej operacji zwraca istniejący wpis albo tworzy go, jeśli nie powstał. Nie tworzy drugiego wpisu. Gdy wynik nadal jest nieznany, nie deklaruje sukcesu ani pewnego niepowodzenia. |
| 4c | To samo zlecenie dochodzi ponownie, np. przez podwójne kliknięcie. | System traktuje je jako tę samą operację i zwraca ten sam wpis. Powtórzenie nie zmienia jego treści, identyfikatora ani czasu przechwycenia. |
| 4d | Aplikacja zostaje zamknięta lub przestaje działać podczas zapisu. | Po uruchomieniu zapisany wpis jest dostępny albo wpis nie istnieje; brak stanu częściowego. Wznowienie tej samej operacji zachowuje zasadę braku duplikacji. Niepotwierdzony tekst, którego nie utrwalono, może być utracony — patrz granica trwałości poniżej. |
| 5a | Wpis zapisano, ale potwierdzenie nie dotarło do użytkownika. | Obowiązuje obsługa nieznanego wyniku z 4b. Potwierdzenie odzyskane po ponowieniu dotyczy tego samego wpisu. |
| 5b | Po potwierdzeniu użytkownik celowo przechwytuje ponownie identyczny tekst. | To nowa operacja i nowy wpis. Równość treści nie jest podstawą usuwania duplikatów. |

## Reguły szczegółowe

- **Treść:** oryginałem jest tekst przekazany w kroku 2. System nie poprawia pisowni, nie skraca go ani nie zastępuje interpretacją. Sprawdzenie pustej treści nie usuwa odstępów lub podziałów wierszy z zapisywanego oryginału.
- **Intencja:** jedna operacja oznacza jedno zlecenie przechwycenia wraz z jego ponowieniami. Rozpoznanie tej operacji jest odpowiedzialnością systemu; użytkownik nie podaje identyfikatora. Ponowienie po restarcie również nie może polegać wyłącznie na porównaniu tekstów.
- **Zmiana tekstu:** poprawienie treści przed zleceniem jest częścią kroku 1. Przy nieznanym wyniku najpierw trzeba ustalić wynik pierwotnej operacji; zmienionego tekstu nie wolno po cichu potraktować jako jej ponowienia. Korekta istniejącego wpisu należy do UC-08.
- **Brak dodatkowego zapisu:** zlecenie przechwycenia uruchamia trwały zapis; nie wymaga późniejszego globalnego „Save”. Konkretny gest interfejsu pozostaje decyzją projektową.
- **Granica trwałości:** potwierdzony wpis przetrwa zwykłe zamknięcie i restart aplikacji oraz awarię jej procesu. Ten przypadek nie gwarantuje zachowania tekstu przed jego utrwaleniem ani odtworzenia po utracie lub uszkodzeniu nośnika. Ochronę przez kopię obejmują UC-09 i UC-10.
- **Ograniczenia tekstu:** liczbowy limit długości i obsługiwane znaki trzeba określić przed implementacją. Każde ograniczenie musi być jawne; przekroczenie nie może powodować cichego obcięcia treści ani fałszywego potwierdzenia zapisu.

## Kryteria akceptacji i plan weryfikacji

Identyfikatory AC oznaczają kryteria tego przypadku, T — planowane testy. Wszystkie testy mają status **niezaimplementowany / nieuruchomiony**. Tabela nie jest raportem ich wykonania.

| Kryterium | Sprawdzalny wynik | Planowany test |
| --- | --- | --- |
| AC-01-01 | Przechwycenie „Harry Potter Wotford” tworzy jeden wpis w inboxie bez wymagania dodatkowych danych i bez zobowiązania. | T-01-01: ścieżka przechwycenia; kontrola treści i braku automatycznych powiązań. |
| AC-01-02 | Potwierdzony wpis po restarcie zachowuje treść, identyfikator, czas przechwycenia i stan nieopracowany. | T-01-02: zapis, zamknięcie, ponowne uruchomienie i odczyt. |
| AC-01-03 | Pusta treść i same białe znaki nie tworzą wpisu; treść z odstępami, polskimi znakami i wieloma wierszami zostaje zachowana bez zmian. | T-01-03: warianty treści na granicy operacji przechwycenia. |
| AC-01-04 | Potwierdzone niepowodzenie zapisu nie tworzy wpisu ani nie pokazuje sukcesu; tekst pozostaje dostępny w działającej aplikacji. | T-01-04: wymuszony błąd zapisu przed utrwaleniem. |
| AC-01-05 | Ponowienie po utracie odpowiedzi kończy się jednym wpisem, zarówno gdy pierwsza próba zapisała dane, jak i gdy ich nie zapisała. | T-01-05: oba warianty nieznanego wyniku; także ponowienie po restarcie. |
| AC-01-06 | Powtórzone zlecenie tworzy jeden wpis; dwa celowo odrębne zlecenia z identyczną treścią tworzą dwa wpisy o różnych identyfikatorach. | T-01-06: powtórzenie zlecenia i osobne przechwycenie tej samej treści. |
| AC-01-07 | Awaria procesu przed lub po utrwaleniu pozostawia odpowiednio zero lub jeden kompletny wpis, bez naruszenia wcześniej zapisanych danych. | T-01-07: kontrolowane przerwanie procesu w obu punktach i odczyt po uruchomieniu. |
| AC-01-08 | Przechwycenie działa bez skonfigurowanej AI i przy niepustym inboxie; nie wymusza przeglądu ani opracowania. | T-01-08: ścieżka użytkowa z istniejącymi wpisami, bez usługi AI. |
| AC-01-09 | Rezygnacja przed zleceniem nie tworzy wpisu ani potwierdzenia zapisu. | T-01-09: wprowadzenie tekstu i rezygnacja przed krokiem 2. |
| AC-01-10 | Zmiana treści przy nieznanym wyniku nie nadpisuje pierwotnego zlecenia ani zapisanego wpisu. | T-01-10: utrata odpowiedzi, próba zmiany tekstu i ustalenie wyniku pierwotnej operacji. |

Próba użytkowa jest oddzielna: użytkownik zapisuje własną lakoniczną myśl bez dopowiadania celu i bez pomocy prowadzącego, po czym wskazuje, czy ma pewność jej zapisania. Obserwujemy potrzebne decyzje i trudności; nie uznajemy samego przejścia testów za dowód małego obciążenia poznawczego.

## Otwarte szczegóły i dalsza praca

Przed implementacją ustalić limit tekstu i zachowanie dla nieobsługiwanych znaków, a następnie dodać testy graniczne do AC-01-03. Sposób rozpoznawania ponowień, odzyskiwania ich po restarcie i sygnalizacji zapisu wymaga projektu technicznego; powyższe gwarancje są jego warunkami. Nie ustalono liczbowego celu czasu odpowiedzi.

Następny krok: przejrzeć ten kontrakt na przykładach błędów i zaprojektować najmniejszy fragment zapisu realizujący gwarancje. UC-09 i UC-10 trzeba rozwinąć przed użyciem produktu na jedynym egzemplarzu danych.
