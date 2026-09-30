# GTD — raport weryfikacji v0.4

Data: 2026-09-14. Status: zakończona pierwsza próba weryfikacyjna wydzielonego mechanizmu przydziału pracy. Nie oznacza to zakończenia weryfikacji całej aplikacji ani zatwierdzenia D1–D5 przez użytkownika.

## Wynik

Mały model planera przeszedł pełne przeszukanie osiągalnych stanów w trzech konfiguracjach. Nie znaleziono niedotrzymania terminu pełnej porcji Q, zakleszczenia ani cyklu, który pomijałby pełną porcję pracy dla któregokolwiek z trzech stale gotowych celów. Osobno przeszło 100 scenariuszy zakłóceń i sześć celowo wprowadzonych błędów zostało wykrytych.

Sprawdzenie wykonano własnym eksploratorem w Pythonie, nie TLC. Lokalny program Java nie uruchamiał się z powodu brakującej biblioteki, a próba pobrania TLC zakończyła się przekroczeniem limitu czasu. Kod modelu, mechanizm sprawdzający i dokładne wyniki są dołączone do pakietu.

## 1. Pełne przeszukanie małego planera

| Konfiguracja | Wzorce planu | Osiągalne stany | Przejścia z rozróżnieniem wejść | Unikalne krawędzie grafu |
| --- | ---: | ---: | ---: | ---: |
| 3 cele, Q = (1, 1, 1), T = 5 slotów | 6 | 203 | 2 448 | 792 |
| 3 cele, Q = (2, 1, 1), T = 6 slotów | 12 | 1 000 | 18 592 | 5 734 |
| 3 cele, Q = (1, 1, 1), T = 6 slotów, dodatkowy wolny slot | 24 | 1 998 | 75 456 | 31 842 |
| **Suma trzech osobnych sprawdzeń** | **42** | **3 201** | **96 496** | **38 368** |

Różne wejścia mogą dawać tę samą krawędź grafu, np. pilna sprawa, która nie ma prawa wyprzeć rezerwacji. Dlatego obie liczby przejść są podane osobno.

W każdej konfiguracji:

- cele pozostają gotowe, dostępność jest zachowana, a wykonawca realizuje wybraną jednostkę pracy;
- na początku każdego slotu można zaproponować dowolny z dopuszczonych wzorców planu; zmiana musi przejść kontrolę istniejących terminów;
- pilna praca może pojawić się dla dowolnego celu i wykorzystać bufor lub wolny slot; nie przejmuje chronionej rezerwacji;
- sprawdzane są wszystkie początkowe fazy cyklu;
- każdy krok przesuwa czas o jeden slot, bez nieskończonej serii operacji administracyjnych w jednej chwili.

Nie zakładamy jako warunku wejściowego, że każdy cel zostanie obsłużony. Sprawdzamy, czy wynika to z przejść planera. Analiza cykli usuwa dla danego celu krawędzie kończące jego Q, a następnie sprawdza, czy pozostał cykl. W modelach bazowych taki cykl nie pozostał.

Kontrola nietrywialności potwierdziła, że rzeczywiście występują: wykonania wszystkich celów, zmiany planu, użycie bufora i wykonanie dokładnie na granicy terminu. W konfiguracji Q = (2, 1, 1) występuje również częściowe wykonanie porcji.

## 2. Najważniejszy znaleziony kontrprzykład

Cel C ma swoją jednostkę pracy w fazie 2. Plan początkowy to: A, B, C, obsługa, bufor. Każdy cel ma Q = 1, a T = 5.

| Kolejny slot | Zastosowany plan | Wykonana praca | Skutek dla C |
| --- | --- | --- | --- |
| 1, faza 0 | A, B, C, obsługa, bufor | A | C nadal oczekuje. |
| 2, faza 1 | A, B, C, obsługa, bufor | B | C nadal oczekuje. |
| 3, faza 2 | A, C, B, obsługa, bufor | B | Rezerwację C przesunięto na fazę 1, która w tym cyklu już minęła. |
| 4, faza 3 | A, B, C, obsługa, bufor | Obsługa | Przywrócenie starego wzorca nie przywraca minionego slotu C. |
| 5, faza 4 | A, B, C, obsługa, bufor | Brak pracy celów | Mija D celu C bez wykonania Q. |

Każdy pojedynczy wzorzec zawiera po jednym slocie dla każdego celu. Mimo to sekwencja zmian łamie termin. Wersja poprawiona odrzuca już zmianę w trzecim slocie: przed dotychczasowym D brakuje zarezerwowanej pracy dla C.

Wniosek projektowy: trzeba sprawdzać pozostałe chronione sloty przed konkretnym D, nie tylko sumę godzin w powtarzalnym cyklu.

## 3. Testy mutacyjne

| Celowo wprowadzony błąd | Wynik | Sposób wykrycia |
| --- | --- | --- |
| Pilna praca może przejąć cudzą rezerwację | Wykryty | Kontrprzykład przekroczenia terminu po 5 slotach. |
| Zmiana planu sprawdza tylko liczbę slotów w cyklu | Wykryty | Kontrprzykład opisany powyżej, po 5 slotach. |
| Częściowe wykonanie jest traktowane jak odnowienie czasu na pełne Q | Wykryty | Przy Q = 2 wykonano tylko jedną jednostkę, a pozostałą stale przesuwano; naruszenie po 6 slotach. |
| Tymczasowe użycie pustego slotu przenosi jego przyszłą własność | Wykryty | Zmiana powtarzalnego planu po jednym użyciu slotu zablokowanego celu. |
| Zawieszenie usuwa wcześniejsze naruszenia | Wykryty | Po niedotrzymaniu terminu i zawieszeniu znikał zapis naruszenia. |
| Przypomnienie zeruje początek blokady | Wykryty | Osiem slotów blokady przy B = 3, a wymagana decyzja nigdy nie powstawała. |

Pierwsze trzy mutacje badano w eksploratorze grafu. Pozostałe trzy sprawdzono osobnymi, odtwarzalnymi scenariuszami. Wykrywanie tych błędów potwierdza czułość sprawdzeń na wybrane usterki, nie pełną poprawność narzędzia sprawdzającego.

W trakcie pracy poprawiono także błąd samego modelu: niebezpieczna zmiana planu powinna zostać odrzucona, ale istniejący niewykonalny plan nie może zatrzymywać zegara. Inaczej zamiast zobaczyć naruszenie terminu, uzyskalibyśmy sztuczne zakleszczenie. Wyniki w tym raporcie pochodzą z ponownego uruchomienia po tej poprawce.

## 4. Scenariusze zakłóceń i kontrola aktywacji

Przeszło 100 deterministycznych scenariuszy:

- 80 kombinacji chwili blokady, długości oczekiwania oraz obecności przypomnień;
- 5 wariantów zawieszenia i wznowienia po niedotrzymaniu terminu;
- 15 kombinacji chwili utraty dostępności i dotkniętej rezerwacji.

Sprawdzano zachowanie przyszłych rezerwacji przy pożyczaniu slotu, nieusuwanie naruszeń, tworzenie i przeterminowanie obowiązku decyzji, ciągłość obsługi niedotkniętych celów oraz wstrzymanie nowych zobowiązań przy konflikcie pojemności.

Osobno oceniono sześć propozycji planu przy dodaniu trzeciego celu. Jedna zachowała rezerwacje dwóch istniejących celów i wykorzystała wolny slot; pięć odrzucono. Po wypełnieniu puli czasu nie było miejsca na dodatkowy stały przydział bez zmiany zobowiązań.

## 5. Granice wyniku

Nie wykazano poprawności całego procesu v1. W szczególności:

- trzy małe konfiguracje nie są dowodem dla dowolnej liczby celów, Q ani produkcyjnego cyklu 336 slotów;
- nie wykonano pełnego przeszukania wspólnego modelu z dowolnymi sekwencjami blokad, zmian dostępności, zawieszeń i aktywacji;
- obsługa UZUPEŁNIENIA po odblokowaniu jest w scenariuszach uproszczona do natychmiastowego powrotu do znanego działania;
- nie sprawdzono pełnego cyklu projektów, E i oceny strategii, wersjonowania kryteriów ani przepustowości kolejki decyzji;
- nie sprawdzono późnych korekt faktów, zmiany strefy/czasu, zapisu danych, restartu ani implementacji interfejsu;
- własny eksplorator nie został niezależnie zweryfikowany; TLC nie zostało uruchomione.

## Następny krok

Mechanizm chronionych rezerwacji ma pierwsze odtwarzalne wyniki. Następna iteracja powinna połączyć stany celu, przydziały i kolejkę decyzji w jednym modelu, obejmując szczególnie przejścia UZUPEŁNIENIE/BLOKADA, zakończenie ostatniego projektu i przeciążenie obsługi administracyjnej. Przed uznaniem bramki do implementacji aplikacji za zamkniętą potrzebne jest również sprawdzenie zakresu przyjętych parametrów i niezależne wykonanie modelu, np. w TLC.
