# GTD — ograniczone odnowienie blokady v0.9

Data: 2026-09-15. Rozszerzenie [v0.8](gtd-tabela-przejsc-v0-8.md), realizujące brakującą ścieżkę W5/W6. U1–U7 pozostają obowiązujące. Odnowienie ograniczonej próby jest wariantem odpowiedzi **Kontynuuję**, nie piątym wynikiem decyzji.

## Rekord próby oczekiwania

Każde jawne odnowienie tworzy osobny rekord: cel i wersja kryterium, pierwotny początek bieżącej blokady, początek próby, jej koniec, chwila reakcji, podstawa, warunek wyjścia i warunek zakończenia próby. Rekord może później otrzymać czas i wynik zakończenia. Pozostałe pola są niezmienne.

Pierwotna blokada nadal jest rejestrowana przez dotychczasowy model: początek, warunek usunięcia i B. Nowe rekordy opisują kolejne odnowienia. Odnowienie zastępuje koniec aktualnej próby, ale **nie zmienia początku całej blokady**. Zakończone próby pozostają w historii.

## Warunki odnowienia

Odpowiedź `continue` z danymi `waiting_trial` musi:

1. Dotyczyć BLOKADY, aktualnej wersji celu i wszystkich przyczyn wybranej sprawy.
2. Zawierać niepustą podstawę nowej próby, warunek wyjścia i warunek jej zakończenia.
3. Określać dodatni, skończony czas próby i wcześniejszą chwilę reakcji.
4. Jawnie potwierdzać zachowanie zaległego zobowiązania, jeśli bieżący przydział jest już przeterminowany. To potwierdzenie nie oznacza wykonania ani odwołania zaległości.
5. Jeśli wymagana jest ocena strategii, zawierać również jej podstawę, warunek zakończenia i ograniczony termin ponownej oceny. Podstawa oczekiwania na zależność nie zastępuje podstawy strategii.
6. Zostać wykonana w jednym dostępnym ADMIN, według wskazanej przez użytkownika sprawy.

Niedopuszczalna odpowiedź zostawia wcześniejszą próbę i sprawę bez zmian; nie odnawia terminu. Koszt nieudanej próby pozostaje roboczym założeniem v0.6.

## Przejścia

| Zdarzenie | Skutek |
| --- | --- |
| Prawidłowe odnowienie | Zamknij poprzednią próbę jako odnowioną, dopisz nową, ustaw nową granicę oczekiwania, zamknij obsługiwaną sprawę. Cel pozostaje BLOKADĄ, bez gotowego działania. |
| Nadeszła chwila reakcji | Dopisz przyczynę reakcji do jednej sprawy celu. Termin odpowiedzi w próbie to minimum końca próby i chwili reakcji + R. |
| Minął koniec próby | Dotychczasowy monitor B dopisuje przyczynę przekroczenia granicy. Nie zmieniaj samoczynnie statusu ani nie uznawaj próby za rozstrzygniętą. |
| Brak odpowiedzi | Zapisz naruszenia terminów przyczyn; sprawa i blokada pozostają widoczne, zegar i niezależna praca działają dalej. |
| Przypomnienie | Zapis bez zmiany początku blokady, końca próby, daty postępu lub terminu decyzji. |
| Usunięcie przeszkody | Zakończ próbę jako odblokowaną; wykonaj dotychczasowe BLOKADA → UZUPEŁNIENIE. Powrót do GOTOWY wymaga osobnej kompletnej odpowiedzi. |
| Zawieszenie / porzucenie / osiągnięcie | Wykonaj dotychczasowe warunki odpowiedzi, zakończ aktualną próbę i zachowaj jej historię. |
| Zmiana zakresu zablokowanego celu | Zachowaj bieżącą próbę i jej historyczną wersję. Edycja nie zmienia daty oczekiwania i nie usuwa blokady; następne odnowienie musi dotyczyć aktualnej wersji. |

## Co pozostaje niezmienne

- Q, D, wykonana część i stan przydziału nie zmieniają się od odnowienia czekania. Nie powstaje nowy przydział i nie znika stara zaległość.
- Rezerwacje nie są przenoszone, a zgoda na oczekiwanie nie tworzy pojemności.
- Daty pracy i postępu nie są zerowane. E można odnowić wyłącznie przy wymaganej, jawnej ocenie strategii z podstawą.
- Niezależne cele zachowują możliwość pracy. Otwarta globalna sprawa konfliktu pozostaje otwarta.

Odnowienie czekania jest możliwe także przy globalnym konflikcie, jeśli istnieje dostępny ADMIN. Nie przyjmuje dodatkowej pracy ani nie wznawia zawieszonego celu. Nie uprawnia do nowych zobowiązań, nie naprawia konfliktu i nie odnawia D.

## Jawne parametry i granice próby

- Badane konfiguracje: Q=(1,1,1)/(2,1,1), T=5/6, R=6, początkowe B=3, E=100. W scenariuszach oceny strategii cel 0 ma pierwszy termin E=2; kolejne oceny podlegają istniejącemu ograniczeniu okresu.
- W małym modelu pojedyncza próba trwa najwyżej 2×T. Jest to granica konfiguracji weryfikacyjnej, nie zatwierdzona maksymalna długość blokady w produkcie.
- Chwila reakcji jest wcześniejsza niż koniec próby. Nie dopuszczamy utworzenia obowiązku reakcji dopiero w chwili, gdy jego termin już upływa.
- Reakcja oznacza otwarcie obowiązku odpowiedzi. Budżet wykrywa niewykonalność powstałej kolejki; model nie rezerwuje z góry każdej przyszłej reakcji. Ta granica prognozowania pozostaje do dopracowania.
- Warunki i podstawy są symbolicznymi deklaracjami człowieka. Model sprawdza ich zapis i mechanikę czasu, nie prawdziwość zewnętrznej prognozy.

**Ograniczona próba nie jest ograniczeniem całego czasu czekania.** Człowiek może wielokrotnie, jawnie odnowić próby. Każde odnowienie kosztuje ADMIN i wymaga podstawy, a cała historia oczekiwania pozostaje. Nie dowodzimy, że cel musi kiedyś osiągnąć wynik albo zostać porzucony.

Wyniki i ograniczenia: [raport v0.9](gtd-raport-weryfikacji-v0-9.md).
