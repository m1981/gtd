# GTD — wspólny model i tabela przejść v0.5

Data: 2026-09-14. Zakres produktu pozostaje zatwierdzony. D1–D5 nadal są założeniami roboczymi. To specyfikacja próby weryfikacyjnej, nie implementacja aplikacji ani akceptacja nowych zasad przez użytkownika.

Wymagania W1–W8 pozostają w `gtd-kontrakt-wlasnosci-v0-2.md`. Tabela v0.4 pozostaje źródłem docelowych przejść niewykonanych w tej próbie. Poniżej opisano aktualną semantykę wspólnego modelu i jawnie oznaczono odstępstwa oraz braki.

## 1. Niejednoznaczności i przyjęte założenia

| ID | Reguła próby | Status |
| --- | --- | --- |
| A01 | Jeden krok trwa jeden abstrakcyjny slot. Fakt zewnętrzny na początku, praca albo obsługa w slocie, wynik na końcu, następnie kontrola terminów. Wykonanie dokładnie w D/R jest terminowe. | Doprecyzowanie techniczne; nie obejmuje późnego zgłoszenia faktu. |
| A02 | Aktywny cel ma dokładnie jeden otwarty przydział. Po upływie D nie tworzymy kolejnych tygodniowych długów. Częściowa i późna praca zasila ten sam przydział. Dopiero pełne Q tworzy następny z D = teraz + T. | Interpretacja D2 wymagająca potwierdzenia przed produktem: zaległość nie narasta o nowe Q za każdy miniony cykl. |
| A03 | BLOKADA → UZUPEŁNIENIE nie zmienia D ani nie daje prawa do pracy. Powrót do GOTOWY wymaga opłaconej odpowiedzi, konkretnego działania i kontroli pojemności. Jeśli D już minął, potrzebna jest jawna odpowiedź `recover_late`; stary D i naruszenie pozostają. | Proponowany wariant semantyki zaległości, nie zatwierdzona zmiana zobowiązania. Zwykłe `continue` nie dopuszcza niewykonalnego terminu. |
| A04 | Decyzja ma koszt 1 lub 2 jednostek administracji. Jednostka zajmuje cały dostępny slot ADMIN. Pracę nad decyzją można podzielić między sloty. Nieudana próba odpowiedzi także zużywa slot; `spent` oznacza wykonanie minimalnego kosztu, nie całkowity czas wszystkich prób. | Abstrakcja techniczna; rzeczywiste koszty wymagają danych. |
| A05 | Obsługujemy otwartą sprawę według (termin, utworzenie, identyfikator). Brak odpowiedzi lub odpowiedź niedopuszczalna pozostawia ją otwartą. Nawet po wykonaniu minimalnego kosztu kolejna próba odpowiedzi zajmuje slot. | Ścisła interpretacja EDF z D1–D5. Blokowanie późniejszych spraw przez najstarszą wymaga decyzji produktowej. |
| A06 | Kontrola pojemności sumuje pozostały koszt kolejnych spraw EDF i porównuje go z dostępnymi slotami ADMIN do ich terminów. Wykrycie niedoboru tworzy jedną otwartą sprawę globalną, kosztującą 1 jednostkę. Jej koszt też wchodzi do budżetu. | Doprecyzowanie techniczne. Otwarcie tej sprawy nie naprawia niedoboru. Nie tworzymy rekurencyjnie kolejnych spraw dla tego samego otwartego konfliktu. |
| A07 | Odpowiedź `restore` potwierdza przywrócenie dostępności i przeznaczenie bufora na ADMIN. Nie zajmuje slotów celów. Konflikt zamyka się tylko po ponownej kontroli kolejki. Częściowa poprawa jest zapisywana, nawet gdy konflikt pozostaje otwarty. | Testowany wariant jawnej zmiany budżetu; nie automatyczne prawo systemu do wykorzystania bufora. |
| A08 | Każdy cel zaczyna z jednym projektem; po jego końcu może mieć samodzielne następne działanie. Wynik pracy, postęp i dowód sukcesu są oddzielnymi faktami. Dowody są symboliczne, potwierdzane przez człowieka. | Abstrakcja; nie testuje prawdziwości dowodów ani hierarchii wielu projektów. |
| A09 | Jedna odpowiedź zamyka jedną sprawę. Zawieszenie, osiągnięcie albo ustalenie działania nie zamyka automatycznie wszystkich innych spraw tego celu. | Zachowawcza interpretacja K06. Powiązanie i łączenie spraw pozostaje blokerem; mogą zostać redundantne sprawy. |
| A10 | Automatyczne wykrywanie terminów, przypomnienia i rejestracja faktów mają zerowy koszt wykonawcy. Świadoma ocena, wybór dalszej ścieżki i odpowiedź korzystają z ADMIN. | Ograniczenie abstrakcji. Wymaga oszacowania rzeczywistego kosztu obsługi produktu. |

T = 5 dla Q = (1,1,1), T = 6 dla Q = (2,1,1); jeden ADMIN i jeden BUFFER w planie początkowym. B = 3, R = 6. E = 100 w testach izolujących inne zjawiska, E = 4 w scenariuszu strategii. To jawna izolacja zakresów, nie dowód ochrony celów przed skutkami dowolnych równoczesnych przekroczeń E. Produkcyjne 30 minut i 336 slotów nie są zweryfikowaną konfiguracją tego modelu.

## 2. Stan

| Składnik | Reprezentacja i historia |
| --- | --- |
| Cel | Stały indeks, status, wersja i lista wcześniejszych wersji, liczba projektów, dostępność działania, daty pracy i postępu, początek blokady, koniec aktualnej próby i termin oceny strategii. |
| Przydział | Stały indeks w księdze, cel, wersja, data utworzenia, Q, D, część wykonana, stan oraz czas zakończenia. Tożsamość i D są niezmienne. |
| Plan | Cykliczna lista właścicieli, bieżąca faza, dostępność każdego wystąpienia fazy. Zmiany i odpowiedzi pojemnościowe mają wpis w historii. |
| Decyzja | Klucz przyczyny, cel lub konflikt globalny, utworzenie, termin, minimalny koszt, wykonany koszt, odpowiedź i czas zamknięcia. Zamknięta decyzja jest niezmienna. |
| Historia | Dopisywane fakty pracy, wyniku, postępu, dowodu sukcesu, zmian i decyzji. Naruszenie identyfikuje typ, przydział/sprawę i termin; nie znika po późnym wykonaniu ani zawieszeniu. |

## 3. Aktualna tabela wykonywalnych przejść

| ID z v0.4 | Zdarzenie | Przejście i skutek w v0.5 |
| --- | --- | --- |
| P01/P02 | Wykonanie | GOTOWY korzysta z dostępnego własnego slotu. Jednostka zasila jeden przydział i zapisuje wynik próby. Pełne Q zamyka przydział, tworzy następny i zachowuje plan. Praca nie jest dowodem postępu. |
| P03 | Koniec projektu | Zmniejsz liczbę projektów; także przy ostatnim przejdź do UZUPEŁNIENIA, usuń gotowe działanie i otwórz sprawę z R. Nie twórz sukcesu. |
| P04/K06 | Kontynuacja | Odpłatna odpowiedź `continue` ustanawia wykonalne działanie i sprawdza pozostałe sloty przed D. Dla już spóźnionego przydziału osobna odpowiedź `recover_late` pozwala wykonać zaległość bez odnowienia D. |
| P05 | Blokada | GOTOWY/UZUPEŁNIENIE → BLOKADA, warunek wyjścia i B w historii. Nie zmieniaj D ani planu. |
| P06 | Przypomnienie | Automatyczny wpis, bez zerowania początku blokady i bez zamknięcia decyzji. Odpłatna reakcja człowieka jest oddzielną odpowiedzią kolejki. |
| P07 | Usunięcie blokady | BLOKADA → UZUPEŁNIENIE, osobna sprawa kontynuacji z R. Zachowaj historyczny początek blokady i wszystkie przydziały. |
| P08 | Postęp | Oddzielny dowód bieżącej wersji, zmiana daty postępu i kolejnego E. Wcześniej otwarte sprawy pozostają do rozstrzygnięcia. |
| P09 | Pożyczenie slotu | Tylko gdy właściciel jest zablokowany, dostępny slot może wykorzystać pierwszy gotowy cel. Przyszła własność się nie zmienia. UZUPEŁNIENIE nie jest w tym modelu podstawą pożyczenia. |
| C03 | Zawieszenie | Opłacona odpowiedź z jawną warunkową ścieżką powrotu. Odwołaj otwarty przydział, zwolnij przyszłe rezerwacje, zachowaj pracę i naruszenia. |
| C05 | Sukces | Opłacone potwierdzenie z dowodem bieżącej wersji; odwołaj pozostałą pracę i zwolnij rezerwacje. Nie przedstawiaj anulowania jako wykonania. |
| C06 | Zakres | Opłacona jawna zmiana: odwołaj stary przydział, dopisz wersję, utwórz nowy przydział i UZUPEŁNIENIE. W próbie Q i rezerwacje pozostają takie same. |
| Z02 | Przeplanowanie | Tylko wszystkie cele GOTOWE, bez konfliktu i zaległych przydziałów. Zachowaj ADMIN/BUFFER, sumy Q i wystąpienia przed dotychczasowym D. Odrzucenie nie zmienia stanu; kolejny krok nadal przesuwa czas. |
| Z04 | Utrata pojemności | Utrata slotu celu albo ADMIN tworzy sprawę globalną. Plan pozostałych celów działa dalej. Predykat konfliktu blokuje możliwość przyjmowania zobowiązań; samo przyjmowanie nie jest wykonane w modelu v0.5. |
| Z05 | Odpowiedź pojemnościowa | `restore` po koszcie ADMIN: potwierdź dostępność i jawnie przeznacz bufor na administrację, przelicz wykonalność. Samo przekroczenie R nie naprawia planu. |
| K01 | Przekroczenie D | Jeden wpis naruszenia i jedna sprawa dla przydziału. Pozostaw otwarty przydział z niewykonaną częścią. |
| K02/K07 | Przekroczenie R | Jeden wpis naruszenia dla sprawy, również uzupełnienia. Pozostaw ją otwartą; nie zatrzymuj pracy pozostałych celów ani zegara. |
| K03 | Granica blokady | Sprawa z R. Jawne `renew_block` po koszcie ustala nową ograniczoną próbę z podstawą i zachowuje pierwotny początek blokady. |
| K04 | Brak efektu | Sprawa strategii z R; GOTOWY → UZUPEŁNIENIE, BLOKADA pozostaje. Kontynuacja wymaga podstawy, warunku zakończenia i nowego końca próby; nie zmienia daty ostatniego postępu. |
| K06 | Odpowiedź | Tylko z jawnym wejściem człowieka, po minimalnym koszcie, w ADMIN i według EDF. Zamknij tylko obsługiwaną sprawę. |

## 4. Poza wykonywalnym zakresem

C01, pełne C02, C04, K05 i pełne Z01/Z03 pozostają opisane w v0.4, ale nie mają pełnych przejść w nowym modelu. Nie wykonano wznowienia, korekt faktów, dowolnego Q/R/B/E, wieloprojektowej hierarchii, zmiany Q ani pełnego planowania wielu zaległości. Trzy aktywne cele są stanem początkowym; wszystkie fazy cyklu są badane.

Wyniki i mapowanie W1–W8: `gtd-raport-weryfikacji-v0-5.md`. Ograniczonych scenariuszy nie należy utożsamiać z pełnym przeszukaniem grafu.
