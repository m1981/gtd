# START TUTAJ — stan na 2026-09-30

Dotychczasowe opracowania znajdują się w [experiment](experiment/START-TUTAJ.md). Przeniesiono 55 plików z zachowaniem treści i struktury; manifest SHA-256 jest w `experiment/MIGRATION.json`. Nie przywracano wcześniej usuniętego ZIP i nie przenoszono metadanych Git ani IDE.

Aktualny kierunek opisuje [pierwszy produkt](product/first-product.md): capture, doprecyzowanie po jednej sprawie, przerwalny przegląd GTD, działanie i kontekst powrotu. Formalne porcje pracy, ADMIN i pakiety naprawcze są zapleczem eksperymentalnym, nie obowiązkowym zakresem nowej implementacji. Szczegóły nowego produktu pozostają propozycją.

[Przegląd starego MVP](product/legacy-mvp-review.md) dokumentuje pięć istniejących trybów Streamlit, zapis YAML, propozycje AI, organizowanie i retrospektywę. 59 istniejących testów przeszło; dodatkowe sprawdzenia wykazały brak ustawiania daty ukończenia i brak metody promptu filtra językowego. Testy nie obejmują rzeczywistego API i UI. Starego repozytorium nie modyfikowano.

Rozpoczęto wymagania funkcjonalne w podejściu Cockburna: [zakres systemu i lista w/poza](product/use-cases/00-scope.md) oraz [aktorzy, cele i priorytety](product/use-cases/01-actor-goals.md), wersje robocze 0.1. Katalog zawiera dziesięć celów użytkownika, granice między nimi i pokrycie wszystkich dwunastu pozycji „W”. Opcjonalna pomoc AI jest wariantem opracowania wpisu. Najbliższy krok: krótkie opisy dziesięciu przypadków, następnie pełny UC-01 z gwarancjami i rozszerzeniami. Nie rozpoczęto implementacji. Nie wracać automatycznie do rozszerzania formalnego modelu. Przeglądy GTD są częścią pierwszego cyklu produktu, nie dodatkiem na końcu.

Kod po angielsku. Żaden plik `.env`, sekret ani prywatny dataset starego projektu nie jest potrzebny do czytania tego przeglądu.

Dodano [słownik pojęć i zasady jednoznacznego języka](product/glossary.md), wersja robocza 0.1. Stosować przy tworzeniu listy aktor–cel, przypadków użycia i testów. Słownik ustala znaczenia, nie schemat bazy ani dodatkowy zakres implementacji. Zaległość oznacza zobowiązanie po rzeczywistym terminie, nie sam nieopracowany wpis. Reguły obsługi dat i zmian zakresu trwającego przeglądu pozostają do doprecyzowania w przypadkach użycia.
