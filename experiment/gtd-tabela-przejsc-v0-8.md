# GTD — zmiana zakresu i wersji kryterium v0.8

Data: 2026-09-15. Rozszerzenie [v0.7](gtd-tabela-przejsc-v0-7.md), oparte na C06 oraz W1/W6/W8. Zatwierdzone [U1–U7](gtd-ustalenia-v1-2026-09-15.md) nadal obowiązują. Zlecenie obejmuje wykonanie modelu zmiany zakresu; opisany niżej protokół edycji jest jawnym wariantem próby, nie osobno zatwierdzonym interfejsem produktu.

## Rozdzielenie edycji i odpowiedzi

Zmiana kryterium jest jawną operacją `revise_scope`, zajmującą jeden ADMIN. Nie jest piątym wynikiem rozstrzygnięcia. Cztery wyniki decyzji pozostają bez zmian. Przyjęcie edycji nie oznacza zamknięcia sprawy, wykonania starego przydziału ani sukcesu.

Operacja wymaga: celu aktywnego lub zawieszonego, aktualnego numeru źródłowej wersji, pełnego zestawu przyczyn sprawy, powodu zmiany i nowego kryterium. Model reprezentuje kryterium opisem i dodatnią całkowitą wartością `target`. Jest to przykład zakresu, nie uniwersalny język kryteriów ani walidacja prawdziwości dowodów.

## Wersje i historia

Każda wersja ma niezmienny rekord: cel, numer wersji, opis, zakres i datę utworzenia. Nowa wersja dopisuje rekord i następuje po poprzedniej. Tożsamość celu nie zmienia się. Dotychczasowe przydziały, daty pracy/postępu, dowody i terminy przyczyn zachowują swoje identyfikatory i wersje.

| Stan przy edycji | Skutek po zaakceptowaniu |
| --- | --- |
| GOTOWY / UZUPEŁNIENIE | Jawnie odwołaj otwarty przydział starej wersji, zachowując jego Q/D i wykonaną część. Utwórz nowy przydział wersji z niezmienionym Q, częścią 0 i D=teraz+T. Ustaw UZUPEŁNIENIE, bez gotowego działania. |
| BLOKADA | Tak samo rozlicz przydział i dopisz wersję, ale zachowaj BLOKADĘ, jej warunek, początek i granicę. Edycja kryterium nie usuwa przeszkody. |
| ZAWIESZONY | Dopisz wersję; nie twórz przydziału, nie rezerwuj czasu, nie wznawiaj celu. Rekord zawieszenia i termin przeglądu pozostają niezmienne. |
| OSIĄGNIĘTY / PORZUCONY | Odrzuć edycję. Zmiana po zakończeniu lub korekta historycznego faktu wymagają oddzielnej specyfikacji. |

Do tej samej sprawy dopisuje się przyczynę `scope_changed`. Wszystkie wcześniejsze przyczyny i ich terminy pozostają. Nowa przyczyna nie odnawia czasu na decyzję. Rozstrzygnięcie dalszej ścieżki wymaga potem jednej kompletnej odpowiedzi zgodnej z U4–U6.

## Warunki i odmowy

- Dla aktywnego celu operacja odtwarza obietnicę pracy nowej wersji, dlatego wymaga braku otwartej globalnej sprawy pojemności i deklarowanej dostępności. Q i prawa do slotów nie zmieniają się; pełny cykl zapewnia nowemu przydziałowi Q przed nowym D. Nie wykorzystujemy edycji do odebrania cudzej rezerwacji.
- Dla celu zawieszonego można zmienić samo kryterium mimo konfliktu globalnego, ponieważ nie przyjmujemy pracy. Późniejsze wznowienie podlega pełnej kontroli z v0.7.
- Nieaktualna wersja źródłowa, niepełny zestaw przyczyn, brak powodu lub kryterium oraz niepoprawny zakres powodują odmowę przed zmianą zobowiązań.
- Przy odpowiedzi odnoszącej się jawnie do wersji odrzucamy nieaktualny numer także przy kontynuacji. Sukces zawsze wymaga dowodu bieżącej wersji. Edycja i osiągnięcie są oddzielnymi operacjami.
- Edycja nie zmienia daty ostatniego postępu ani E; nie jest nową próbą strategii sama z siebie. Kontynuacja po upływie E nadal wymaga podstawy, warunku końca i ograniczonego czasu próby.

Odwołanie starej niewykonanej części jest **jawną zmianą zobowiązania**, nie wykonaniem zaległości. Wcześniejsze spóźnienie pozostaje w historii, a jego przyczyna w sprawie wymaga rozliczenia. Model nie twierdzi, że odwołana praca została wykonana.

## Raport sukcesów

Model zwraca osobny wiersz dla każdej wersji:

- `achieved` — istnieje zapis dowodu sukcesu dokładnie tej wersji;
- `superseded` — wersja została zastąpiona, bez przypisanego jej dowodu sukcesu;
- `not_achieved` — aktualna wersja nie ma zarejestrowanego potwierdzenia sukcesu.

Dowody postępu również są filtrowane po wersji. Globalna historyczna data ostatniego postępu nie jest dowodem postępu nowej wersji. Wartości raportu dotyczą zapisanych faktów, nie ustalenia prawdy o świecie zewnętrznym.

Przykład: wersja 1 wymagała 10 deklarowanych jednostek, wersja 2 wymaga 5. Po potwierdzeniu sukcesu wersji 2 raport pokazuje wersję 1 jako zastąpioną, a wersję 2 jako osiągniętą. Nie przypisuje dowodu do obu wersji.

## Jawne ograniczenia wariantu

Próba rozlicza edycję i późniejszą odpowiedź w osobnych slotach ADMIN. Może to ujawnić niewykonalny termin wcześniejszej sprawy; nie przesuwamy go automatycznie. Użytkownik nie zatwierdził osobno takiego kosztu interfejsu — jest to zachowawczy wariant wykonawczy do oceny.

Zmiana Q, pełne przeplanowanie, zmiana kryterium zakończonego celu, korekty faktów i walidacja dowodów pozostają poza zakresem. T=5/6 i Q=(1,1,1)/(2,1,1) są parametrami abstrakcyjnej próby. Regresja obejmuje również konfiguracje aktywacji T=6/7. Wyniki: [raport v0.8](gtd-raport-weryfikacji-v0-8.md).
