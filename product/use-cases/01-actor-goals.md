# Aktorzy i cele pierwszego produktu

Data: 2026-09-30. Wersja: 0.1. Status: roboczy katalog celów i proponowanych priorytetów. Podstawa: [zakres](00-scope.md), [słownik](../glossary.md) i [kolejność dostarczania produktu](../first-product.md). Dokument nie oznacza gotowych przypadków użycia ani wykonanych testów.

Granica systemu pozostaje bez zmian: Osobisty asystent GTD jako cała aplikacja. Poniżej wskazujemy wyniki wartościowe dla użytkownika, a nie ekrany, operacje bazy ani wszystkie czasowniki ze słownika. Identyfikatory UC są stałymi odwołaniami do przyszłych przypadków użycia; numer nie oznacza kolejności implementacji.

## Aktorzy

| Aktor | Rola | Cel lub udział |
| --- | --- | --- |
| Użytkownik | Główny aktor wszystkich poniższych celów. | Zarządza własnymi sprawami; określa zamiary, podejmuje decyzje i deklaruje wynik pracy. To jedna rola także podczas eksportu i odtwarzania danych. |
| Zewnętrzna usługa AI | Opcjonalny aktor wspierający opracowanie wpisu. | Na żądanie systemu dostarcza pytanie lub propozycję na podstawie wybranego kontekstu. Nie przyjmuje zobowiązań w imieniu użytkownika i nie jest inicjatorem odrębnego celu użytkowego. |

Osoby wymienione w zapisie nie stają się aktorami aplikacji. Baza danych, zegar, karta powrotu i mechanizm zapisu są częścią rozwiązania, nie dodatkowymi aktorami tego katalogu.

## Znaczenie priorytetów

- **P1 — niezbędne w pierwszym używalnym cyklu:** wszystkie cele z tabeli poniżej. Brak któregokolwiek pozostawia lukę w proponowanym zakresie: codziennej obsłudze, możliwości poprawienia danych lub ich odzyskania. Nie oznacza to, że wszystkie trzeba implementować naraz.
- **P2 — pomoc uzupełniająca w pierwszym zakresie:** opcjonalna pomoc AI wewnątrz UC-02. Można ją dostarczyć po ręcznej ścieżce; nie jest warunkiem korzystania z produktu. Pozostaje w zakresie SC-03.

Priorytet oznacza znaczenie dla wydania. Kolejność opracowania i dostarczania podajemy oddzielnie. Nie obniżamy priorytetu przeglądu tylko dlatego, że łatwiej zacząć od zapisu.

## Lista aktor cel priorytet

Wszystkie pozycje opisują cele użytkownika. Wynik w tabeli określa granicę przyszłego przypadku; pełne gwarancje i rozszerzenia powstaną w kolejnych dokumentach.

| ID | Aktor | Cel użytkownika | Wynik osiągnięcia celu w systemie | Priorytet | Podstawa zakresu |
| --- | --- | --- | --- | --- | --- |
| UC-01 | Użytkownik | Zachować myśl do późniejszego opracowania. | Wpis z oryginalną treścią jest trwale zapisany i dostępny w inboxie bez obowiązkowej klasyfikacji. | P1 | SC-01, SC-15 |
| UC-02 | Użytkownik | Ustalić znaczenie wpisu i zdecydować, co z nim zrobić. | Wybrany sposób postępowania jest zapisany, a wynik opracowania dostępny w odpowiednim miejscu: działanie, projekt, oczekiwanie, kiedyś/może, materiał lub odrzucenie. Przyjęte zmiany są odróżnione od szkicu i propozycji. | P1; pomoc AI P2 | SC-02, SC-03, SC-05, SC-07, SC-08, SC-15 |
| UC-03 | Użytkownik | Uaktualnić sposób prowadzenia istniejącej sprawy. | Zapis odpowiada nowej decyzji: np. zmieniono rezultat projektu, określono następne działanie, uzupełniono materiał, zapisano oczekiwanie, zmieniono rzeczywisty termin, przeniesiono sprawę do kiedyś/może lub zamknięto projekt z podanym wynikiem. | P1 | SC-05, SC-07, SC-08, SC-13, SC-14 |
| UC-04 | Użytkownik | Przeprowadzić przegląd własnych spraw w określonym zakresie. | Użytkownik ocenił sprawy objęte zakresem; system zachował wynik przeglądu. W trakcie i po przerwaniu rozróżnia przejrzane, pominięte i pozostałe sprawy. | P1 | SC-08, SC-10, SC-11, SC-15 |
| UC-05 | Użytkownik | Wybrać działanie i odzyskać kontekst potrzebny do rozpoczęcia. | Wybrane istniejące działanie jest przedstawione z dostępnym uzasadnieniem, miejscem przerwania, pierwszym krokiem i materiałami; braki są jawne. Sam odczyt nie zmienia zobowiązań ani stanu wykonania. | P1 | SC-12 |
| UC-06 | Użytkownik | Zachować wynik pracy i miejsce, od którego będzie mógł wrócić. | Notatka z pracy i ewentualna deklaracja ukończenia, oczekiwania lub rezygnacji są zapisane zgodnie z decyzją użytkownika. Ukończenie działania ma zapisaną datę i nie zamyka automatycznie projektu. | P1 | SC-13, SC-15 |
| UC-07 | Użytkownik | Odnaleźć wcześniej zachowaną sprawę lub materiał. | Użytkownik dociera do wybranego zapisu i jego treści, także poza inboxem. Samo odnalezienie nie oznacza przejrzenia, wznowienia zobowiązania ani wykonania. | P1 | SC-07 |
| UC-08 | Użytkownik | Poprawić omyłkowo zapisane dane lub oznaczenie ukończenia. | Błędny zapis jest skorygowany, oryginalna treść przechwycenia pozostaje zachowana, a podstawowa historia pozwala rozpoznać korektę. | P1 | SC-14 |
| UC-09 | Użytkownik | Zachować własną kopię danych poza bieżącym zbiorem aplikacji. | Użytkownik otrzymuje kopię w obsługiwanym formacie przeznaczoną do późniejszego odtworzenia. Sam eksport nie dowodzi jeszcze, że sprawdzono odtworzenie. | P1 | SC-15 |
| UC-10 | Użytkownik | Odzyskać swoje dane z wcześniej zachowanej kopii. | Poprawna kopia w obsługiwanym formacie została odtworzona i dane są dostępne do dalszej pracy. Obsługa błędnej kopii i istniejących danych wymaga jawnych gwarancji. | P1 | SC-15 |

## Granice między celami

- **UC-02 i UC-03:** pierwszy opracowuje wpis z inboxu, drugi aktualizuje już prowadzoną sprawę. UC-03 obejmuje zarówno projekt, jak i samodzielne działanie; nie wymaga tworzenia projektu dla każdej zmiany.
- **UC-03 i UC-08:** nowa decyzja wynikająca ze zmiany zamiaru należy do UC-03; naprawa błędnie zapisanego zamiaru lub omyłkowego oznaczenia do UC-08. Nie wymagamy dwóch osobnych formularzy.
- **UC-03 i UC-06:** UC-06 zachowuje wynik konkretnej pracy i kontekst powrotu. Szersza decyzja o dalszym prowadzeniu lub zamknięciu projektu należy do UC-03, także gdy użytkownik podejmuje ją bezpośrednio po pracy.
- **UC-04:** przegląd może prowadzić do opracowania wpisu, aktualizacji sprawy lub korekty. Nie powielamy w nim reguł UC-02, UC-03 i UC-08. Przegląd dopuszcza również świadome potwierdzenie, że dotychczasowy zapis pozostaje aktualny.
- **UC-05 i UC-07:** odzyskanie kontekstu działania służy rozpoczęciu pracy; odnalezienie zapisu może służyć jedynie odczytaniu materiału. Nie każde wyszukanie rozpoczyna pracę.
- **UC-09 i UC-10:** eksport i odtworzenie mają różne wyzwalacze, wyniki i ryzyka. Rozdzielamy je, żeby nie uznać samego utworzenia pliku za sprawdzone odzyskiwanie danych.

To granice opisu zachowania, nie obowiązkowe podziały interfejsu, modułów ani usług.

## Zachowania wspólne i warianty

Nie otrzymują osobnego UC tylko dlatego, że wymagają operacji technicznej:

| Zachowanie | Gdzie je opisać |
| --- | --- |
| Przerwać doprecyzowanie i wrócić do zapisanych odpowiedzi. | Warianty UC-02. Przerwanie zachowuje szkic, ale nie udaje ukończonego opracowania. |
| Poprosić AI o pomoc, poprawić, przyjąć lub odrzucić propozycję. | Warianty UC-02. Ręczna ścieżka musi działać bez usługi; przyjęcie zawsze dotyczy wskazanej zmiany. |
| Przerwać przegląd, pominąć sprawę, wznowić sesję. | Warianty UC-04. Koniec sesji i ukończenie całego zakresu pozostają różnymi wynikami. |
| Trwale zapisać zmianę i wrócić po zamknięciu aplikacji. | Gwarancje przypadków zmieniających dane. UC-01, UC-02, UC-04 i UC-06 wymagają szczególnej uwagi na przerwanie. |
| Ponowić operację po niepewnym wyniku zapisu. | Rozszerzenia odpowiednich przypadków zmieniających dane; ponowienie nie może tworzyć niezamierzonych duplikatów. |
| Zobaczyć termin lub sprawę po terminie. | Odczyt przy przeglądzie UC-04 i odnalezieniu UC-07; zapis i świadoma zmiana terminu w UC-02 lub UC-03. Bez automatycznego przekładania. |
| Zapisać opcjonalne uzasadnienie lub powiązanie z celem. | UC-02 lub UC-03; odczyt w UC-05. Nie tworzymy osobnego zarządzania hierarchią celów. |

## Kontrola pokrycia zakresu

Każda pozycja „W” ma miejsce rozwinięcia. Jest to pokrycie na poziomie katalogu, nie dowód kompletności scenariuszy ani działania oprogramowania.

| Zakres | Przypadki odpowiedzialne za rozwinięcie |
| --- | --- |
| SC-01 | UC-01 |
| SC-02 | UC-02 |
| SC-03 | UC-02, wariant pomocy AI P2 |
| SC-05 | UC-02, UC-03 |
| SC-07 | UC-02, UC-03, UC-07 |
| SC-08 | UC-02, UC-03, UC-04; odczyt UC-07 |
| SC-10 | UC-04 |
| SC-11 | UC-04 |
| SC-12 | UC-05 |
| SC-13 | UC-03, UC-06 |
| SC-14 | UC-03, UC-08 |
| SC-15 | UC-01, UC-02, UC-04, UC-06, UC-09, UC-10; trwałość zmian także UC-03 i UC-08 |

Pozycje poza zakresem SC-04, SC-06, SC-09, SC-16, SC-17, SC-18, SC-19 i SC-20 nie otrzymują przypadków do implementacji. Pomoc AI nie rozszerza ich pośrednio: nie wysyła wiadomości, nie robi zakupów ani rezerwacji i nie podejmuje samodzielnie zobowiązań.

## Kolejność dalszego opracowania

1. Napisać krótkie opisy wszystkich dziesięciu przypadków: sytuacja wejściowa, zasadnicza interakcja i wynik. Pozwoli to sprawdzić granice UC-02, UC-03, UC-06 i UC-08, zanim powstaną szczegółowe specyfikacje.
2. Rozwinąć UC-01 jako pierwszy pełny przypadek: wyzwalacz, warunki wstępne, gwarancje, scenariusz główny oraz rozszerzenia, w tym błąd zapisu i ponowienie. To pierwszy fragment A proponowanej kolejności dostarczania.
3. W tym samym etapie A dopracować UC-09 i UC-10 przed użyciem na jedynym egzemplarzu danych. Następnie UC-02 i potrzebną część UC-03 (etap B), UC-04 (C), UC-05 i UC-06 (D). UC-07 i UC-08 dostarczać wraz z obsługiwanymi zapisami, nie dopiero po pilotażu.
4. Dla szczegółowych przypadków dopisać kryteria akceptacji i powiązania z testami. Weryfikację techniczną oddzielić od próby użytkowej całego cyklu A–D.

Podczas rozwijania przypadków trzeba rozstrzygnąć: minimalne dane kończące opracowanie i powiązanie jego wyników (UC-02); domykanie projektu przy niewykonanych działaniach (UC-03); zmiany i nowe sprawy w trwającym przeglądzie (UC-04); interpretację dat bez godziny (UC-02/03/04); zakres historii i skutki korekty (UC-08); zawartość kopii oraz postępowanie z istniejącymi danymi przy odtworzeniu (UC-09/10). Nie wymagamy tych odpowiedzi do stworzenia krótkich opisów, ale muszą zostać ustalone przed implementacją zależnych zachowań.
