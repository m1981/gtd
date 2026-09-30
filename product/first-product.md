# Pierwszy produkt — GTD pomagające rozpocząć i wrócić

Data: 2026-09-29. Status: propozycja zakresu po odłożeniu formalnych modeli do `experiment`. Przeniesienie materiałów nie oznacza, że wszystkie poniższe szczegóły zostały już zatwierdzone. Nie rozpoczęto implementacji.

## Obietnica

Zapisuję myśl bez formularza. Mogę później z niewielką pomocą ustalić, czym ona jest i co z nią zrobić. Przeglądam swoje sprawy porcjami. Po przerwie wracam do zachowanego miejsca i rozumiem następny krok.

Pierwszy produkt obsługuje cały mały cykl GTD, a nie samą kartę. Nie obiecuje, że wszystko zostanie wykonane, ani że każdy pomysł stanie się zobowiązaniem.

## Trzy miejsca w interfejsie

1. **Zapisz:** jedno pole, natychmiastowy trwały zapis, oryginalna treść i ID wpisu. Brak obowiązkowego celu, projektu, tagów lub czasu.
2. **Przejrzyj:** wybór opracowania inboxu albo przeglądu; jedna sprawa na ekranie, kontekst i opcjonalna propozycja. Zatwierdź, popraw lub zostaw na później. Sesję można przerwać i wznowić; jej koniec nie wymaga inbox zero.
3. **Działaj:** istniejące następne działania; po otwarciu krótka karta „po co / na czym skończyłem / pierwszy ruch / materiały”. Zakończ, zapisz miejsce przerwania lub oznacz oczekiwanie. Nie wymagamy nowego planowania przed każdym startem.

Cele i projekty są kontekstem, nie obowiązkową hierarchią każdej sprawy. Pojedyncze działanie nie musi mieć projektu, projekt nie musi mieć sformalizowanego celu. Jawny rezultat projektu pomaga określić koniec; nie utożsamiamy liczby odhaczeń z procentem osiągnięcia celu.

## Minimalne opracowanie wpisu

Decyzja użytkownika rozróżnia: działanie, projekt, oczekiwanie, kiedyś/może, materiał albo odrzucenie. Dla projektu wystarczy opis oczekiwanego rezultatu i jeden znany następny krok; brak kroku pozostaje widoczny, bez blokowania całej aplikacji. Nie wymagamy pełnego planu.

Przy niejasnym haśle asystent zadaje jedno pytanie, zamiast wypełniać cały formularz domysłami. Propozycja ma pochodzenie i czeka na potwierdzenie. AI jest opcjonalną pomocą: awaria, brak klucza lub niepoprawna odpowiedź nie blokują przechwycenia i ręcznej obsługi. Wysyłany kontekst powinien być ograniczony do potrzeb danej operacji, a nie całej bazy domyślnie.

Przykład „Harry Potter Wotford”: pomysł, nieznana kwota, 6 dzieci i 4 dorosłych, proponowane oszacowanie wejścia. Nie dopisujemy rezerwacji ani zobowiązania wyjazdu. Pozytywna ocena czytelności karty nie zatwierdza automatycznie proponowanego zadania.

## Przeglądy są w pierwszym zakresie

Przegląd obejmuje inbox, rzeczywiste terminy, aktywne projekty i następne działania, oczekiwanie oraz kiedyś/może. Porcja i przerwanie pomagają przejść proces; nie mogą na stałe schować niewygodnych kategorii.

Sesja zapisuje rodzaj przeglądu, listę identyfikatorów do obejrzenia, miejsce przerwania i wynik obsługi każdego wpisu. Pominięty element nie jest uznany za przejrzany. Po przerwie pokazujemy, co zostało i co zmieniło się od ostatniego przejrzenia. Szczegóły doboru porcji ustalimy w próbie, bez wymuszania arbitralnej liczby.

Osobno widoczne są najbliższe rzeczywiste terminy i nieprzejrzane sprawy. Wersja powrotu po przerwie nie wymaga rozliczenia całej historii, ale nie przedstawia zaległości jako wykonanych. Przegląd ukończonych działań może dać informację zwrotną; nie zastępuje przeglądu pozostałych zobowiązań.

## Minimalna konstrukcja techniczna

Proponuję jedną aplikację Python z prostym lokalnym interfejsem i SQLite. Można wykorzystać doświadczenie oraz fragmenty starego Streamlit MVP po sprawdzeniu, bez przenoszenia go w całości. Wybór interfejsu pozostaje do potwierdzenia; nie potrzebujemy mikroserwisów, brokera ani ogólnego frameworka workflow.

Minimalne dane: wpis z ID i oryginałem, opcjonalny projekt/cel, następne działanie, materiały, notatka miejsca przerwania, propozycja AI i sesja przeglądu. Proste operacje aplikacyjne: capture, clarify, accept proposal, postpone, complete, save context, start/resume review. Każda zaakceptowana zmiana zapisuje się transakcyjnie; powtórzenie tej samej operacji nie tworzy drugiego wpisu. Eksport/kopia i odtworzenie wymagają sprawdzenia przed używaniem na jedynym egzemplarzu danych.

Przechwycenie notatki i każda odpowiedź podczas doprecyzowania są trwałe także przed finalną klasyfikacją. To usuwa konieczność pamiętania o Save. Historia potrzebna do odzyskania i wyjaśnienia zmiany może być prostym dziennikiem; nie budujemy pełnego event sourcingu.

## Kolejność dostarczania

| Fragment | Artefakt | Warunek zakończenia |
| --- | --- | --- |
| A. Zapis i powrót | Jedno pole, lista wpisów, SQLite, eksport, test restartu i ponowienia. | Zapis nie ginie po zamknięciu; ponowienie nie duplikuje danych. |
| B. Opracowanie jednej sprawy | Jeden wpis, opcjonalna pomoc AI, zachowany szkic, zatwierdzanie i karta. | Działa również bez AI; można przerwać na dowolnym pytaniu i wrócić. |
| C. Minimalny przegląd GTD | Kategorie, porcja, checkpoint, rozróżnienie przejrzane/pominięte. | Wszystkie kategorie są dostępne; przerwanie i nowe dane nie powodują fałszywego „przegląd zakończony”. |
| D. Działanie i kontekst powrotu | Oznaczenie wyniku/oczekiwania i krótki zapis stanu. | Powrót do realnej sprawy jest możliwy; ukończenie zapisuje datę, nie tylko checkbox. |
| E. Pilot jednej osoby | Kilka realnych spraw i co najmniej jeden powrót po przerwie oraz przegląd. | Obserwacje wysiłku, pomocy, kosztu utrzymania i problemów; decyzja co usunąć lub poprawić. |

Pierwszy używalny cykl obejmuje A–D; samo A lub sama karta jest demonstracją fragmentu. Nie czekamy z prototypem rozmowy na gotowość całego zapisu.

## Weryfikacja bez osobnego produktu do weryfikacji

Mała tabela potrzeba → zachowanie → test → wynik wystarczy. Testy obejmują przede wszystkim utratę danych, duplikaty, pomylenie propozycji z decyzją, braki/stary kontekst oraz przerwanie przeglądu. Kilka testów pełnych ścieżek plus testy logiki; bez wymogu nowego model checkera przed pierwszym interfejsem.

Walidacja użytkowa pozostaje oddzielna: czy łatwiej wejść, zrozumieć następny ruch i wrócić; ile pomocy i decyzji potrzeba. Zestaw testów technicznych nie mierzy tych efektów.

## Odłożone mechanizmy

Obowiązkowe Q/T, budżety ADMIN, sprawy z terminami naruszeń jako uniwersalny mechanizm, pakiety naprawcze, pełna optymalizacja planu i rozbudowany generator traceability pozostają w `experiment`. Rzeczywiste terminy nadal mają znaczenie. Zachowujemy rozróżnienie pracy i sukcesu, pochodzenie propozycji oraz potrzebną historię.

Integracja Todoist, głos, zakupy i AI Coach mogą wrócić po pilotażu, jeśli rozwiązują obserwowany problem. Istnienie kodu starej funkcji nie jest wystarczającym powodem jej włączenia do nowego produktu.
