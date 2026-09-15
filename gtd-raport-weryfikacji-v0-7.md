# GTD — raport weryfikacji v0.7

Data: 2026-09-15. **Wykonano cykl zawieszenie → przegląd → wznowienie tego samego celu**, z ponowną kontrolą pojemności i zachowaniem historii. Jest to model weryfikacyjny, nie implementacja produktu.

## 1. Wynik

Przed rozszerzeniem odtworzono v0.6 do osobnego pliku i porównano całe struktury JSON, w tym ślady: brak rozbieżności. Historyczne pliki źródłowe i wyniki zachowano.

| Sprawdzenie v0.7 | Wynik | Zakres |
| --- | --- | --- |
| Nowe scenariusze | 143 przeszły | 13 rodzajów × wszystkie fazy T=5/6 dla Q=(1,1,1)/(2,1,1). |
| Regresja v0.6 na nowym modelu | 169 przeszło | Wykonano wszystkie ciała scenariuszy v0.6 z klasą Model v0.7; nie tylko powtórzono stary program. |
| Drzewo odpowiedzi po zawieszeniu | 125 przebiegów końcowych, 545 kroków | Pięć faz, stałe przygotowanie zawieszenia, potem 12 slotów. W każdym dostępnym ADMIN wszystkie otwarte sprawy, cztery wyniki celu lub odpowiedź globalna, odpowiedź bez działania i brak odpowiedzi. |
| Kontrola osiągalności | 10 przejść wznowienia; 50 końcowych przebiegów z zaległym przeglądem zawieszonego celu | W drzewie wyborów występują zarówno skuteczny powrót, jak i brak decyzji, bez ukrytego założenia, że człowiek zawsze odpowiada. |
| Przypadki graniczne historii | 4 przeszły | Częściowa stara porcja, stare naruszenie pracy, wygasła strategia, wznowienie dokładnie w terminie odpowiedzi. Każdy ma zapisany ślad. |
| Mutacje | 5 wykrytych | Te same przejścia i inwarianty z celowym błędem; pełne kontrprzykłady w JSON. |

Nowe scenariusze obejmują wznowienie, powtórzenie cyklu, potwierdzanie usunięcia zależności, odrzucenie braku działania, porzucenie i sukces z zawieszenia, pominięty przegląd, ponowne zawieszenie, naprawę po zaległym przeglądzie, zajęcie uwolnionych slotów przez nowe cele, globalny konflikt, utratę ADMIN i wcześniejszy przegląd na żądanie.

Nie wykonano pełnego grafu stanów. Drzewo ma stały scenariusz przygotowawczy i nie obejmuje wszystkich przeplotów zdarzeń zewnętrznych. Liczby kroków nie oznaczają unikalnych krawędzi całego modelu. Regresja 169 scenariuszy nie jest ponownym wykonaniem całej eksploracji v0.6 na rozszerzonym modelu.

## 2. Co model teraz egzekwuje

- Zawieszony cel pozostaje widoczny, ale nie ma otwartego przydziału i nie nalicza Q za czas zawieszenia.
- Każde zawieszenie i jego termin przeglądu są osobnym zachowanym rekordem. Przypomnienie nie przesuwa terminu ani nie kończy zawieszenia.
- Przegląd otwiera przyczynę w jednej sprawie celu. Brak odpowiedzi staje się naruszeniem; nie powoduje automatycznego wznowienia, porzucenia ani ukrycia celu.
- Wznowienie jest opłaconą odpowiedzią „Kontynuuję”. Wymaga działania, aktualnej wersji kryterium, wymaganej gotowości zależności, wolnych slotów i rozwiązania globalnego konfliktu.
- Powstaje nowy przydział tego samego celu z Q, zerową wykonaną częścią i D=teraz+T. Stare przydziały nie są otwierane ponownie. Daty rzeczywistej pracy, postępu i historia blokady pozostają.
- Ponowne zawieszenie, porzucenie i sukces zamykają sprawę i właściwy rekord zawieszenia. Jedna decyzja kosztuje jeden ADMIN.

Szczegółowe założenia, w tym interpretacja „przegląd otwiera sprawę, odpowiedź ma czas R”, są w [tabeli v0.7](gtd-tabela-przejsc-v0-7.md). Nie przedstawiamy ich jako odrębnie zatwierdzonych parametrów produktu.

## 3. Przebiegi i ujawnione ograniczenia

### Poprawny powrót

`resume`, Q=(1,1,1), faza 0: zawieszenie kończy się zapisem decyzji w t=4, przegląd ma datę 7, sprawa termin 13. Odpowiedź w t=9 wznawia ten sam cel. Nowy przydział zostaje wykonany w badanym pełnym cyklu przed swoim D. Stare rekordy celu pozostają identyczne.

Przypadek częściowego Q zaczyna się od jednej wykonanej jednostki z Q=2, po czym następują blokada i zawieszenie. Stara jednostka zostaje w odwołanym przydziale. Nowy przydział po wznowieniu ma wykonaną część 0. Osobny przypadek zachowuje wcześniejsze naruszenie D=5 także po zawieszeniu i ponownym przyjęciu pracy.

### Brak miejsca nie daje prawa odebrać cudzych rezerwacji

`capacity_taken`: po zawieszeniu sloty zostają wykorzystane przez nowe zobowiązania. W terminie przeglądu nie ma wystarczającego FREE. Odpowiedź „Kontynuuję” jest odrzucona; cel pozostaje zawieszony ze sprawą. Model nie odbiera slotów nowym celom. Po nieudanej próbie może dodatkowo powstać konflikt administracji, jeśli przed terminem nie pozostaje już możliwa obsługa.

### Spóźniony przegląd i koszt jawnej naprawy

`history_recovery`, faza 0: zawieszenie w t=4, przegląd w 7, termin odpowiedzi 13. Brak decyzji pozostawia naruszenie i globalną sprawę niedoboru administracji. W t=19 człowiek jawnie zawiesza ponownie do przeglądu w 29; stara sprawa zostaje rozliczona z zachowaniem naruszenia. W t=24 opłaca odpowiedź globalną. W t=30 skutecznie wznawia cel.

To ujawnia koszt zachowanej polityki v0.6: nierozwiązany globalny konflikt blokuje wznowienie, a przeszłego terminu sprawy nie da się uczynić wykonalnym. Pokazano drogę wyjścia przez jawne ponowne zawieszenie i naprawę konfliktu, bez zerowania historii. **Nie twierdzimy, że jest to najprostszy interfejs dla człowieka.** Łączenie odpowiedzi globalnej z lokalną naprawą pozostaje kwestią do dopracowania; v0.7 nie wprowadza takiego nowego uprawnienia po cichu.

### Odrzucona odpowiedź może zużyć jedyną szansę na termin

Przy zawieszeniu po blokadzie brak potwierdzenia gotowości zależności powoduje odmowę wznowienia. Jeśli następny ADMIN nie mieści się już w terminie sprawy, powstaje konflikt. Scenariusz `blocked_resume` zachowuje tę odmowę, a następnie przechodzi przez jawne ponowne zawieszenie, naprawę i potwierdzone wznowienie. Nie wyłączono trudnych faz cyklu ani nie przesunięto starego terminu.

W pierwszej wersji przygotowania testu niektóre fazy pomijały ADMIN w chwili tworzenia prośby o zawieszenie. Powstawał rzeczywisty konflikt jeszcze przed badanym powrotem. Przygotowanie pozytywnego scenariusza poprawiono tak, by prośba i jawna odpowiedź mogły zostać obsłużone w tym samym slocie ADMIN. Negatywne przypadki konfliktu i spóźnienia pozostały osobnymi testami, a cały zestaw uruchomiono ponownie.

## 4. Mutacje

| Błąd | Wykrycie | Liczba slotów śladu |
| --- | --- | ---: |
| Brak automatycznego otwarcia przeglądu | `due_review_created` | 7 |
| Wznowienie ignoruje globalny konflikt | `resume_requires_resolved_capacity` | 9 |
| Wznowienie zabiera cudze sloty | `protected_quota` | 24 |
| Wznowienie otwiera stary odwołany przydział | `closed_job_immutable` | 9 |
| Wznowienie zeruje daty pracy/postępu | `work_is_not_progress` | 9 |

Każdy kontrprzykład zawiera parametry reprodukcji, pełną historię, przydziały, zawieszenia i ślad odpowiedzi. Mutacje badają czułość inwariantów; nie stanowią niezależnej certyfikacji modelu.

## 5. Pokrycie W1–W8

| Własność | Przyrost pokrycia w v0.7 | Pozostała granica |
| --- | --- | --- |
| W1 | Zachowanie tożsamości, dat, wersji, historii i widoczności zawieszonego celu przy wznowieniu. | Brak trwałego zapisu, korekt i restartu. |
| W2 | Powrót wymaga konkretnej ścieżki; brak odpowiedzi lub odmowa pozostawia widoczną sprawę i status. | Symboliczna gotowość, bez pełnej struktury projektów. |
| W3 | Ponowne przyjęcie pracy sprawdza FREE, Q, dostępność, pozostałą administrację i konflikt globalny. | Brak ogólnego algorytmu naprawy planu i dowodu dla produkcji. |
| W4 | Nowe Q/D po wznowieniu, brak podwójnego zaliczenia starej pracy, terminowa pierwsza porcja w pozytywnych scenariuszach; cel 2 pracuje bez naruszeń w nowych scenariuszach i drzewie. | Skończony horyzont, nie ogólna gwarancja żywotności. |
| W5 | Informacja o nierozwiązanej zależności przetrwa zawieszenie; powrót wymaga jej potwierdzonej gotowości. | Brak pełnej semantyki ograniczonego odnowienia oczekiwania i zewnętrznej walidacji. |
| W6 | Upływ oceny strategii w zawieszeniu nie pozwala na bezpodstawną nową próbę; daty postępu nie są zerowane. | Symboliczne dowody; badany pojedynczy przypadek z E=8 dla celu 0. |
| W7 | Przegląd ma sprawę i termin reakcji, naruszenie jest zachowane po ponownym zawieszeniu i wznowieniu. | Brak gwarancji odpowiedzi człowieka; koszt obsługi nieudanych prób nadal jest roboczą abstrakcją. |
| W8 | Wznowienie zachowuje kryterium; sukces z zawieszenia wymaga dowodu właściwej wersji. | Pełna zmiana zakresu i jej współdziałanie z kolejką nadal poza modelem. |

## 6. Stan roadmapy i następny krok

Zaplanowany cykl zawieszenia, przeglądu i wznowienia został wykonany oraz sprawdzony w opisanym zakresie. Pełny produkt nadal nie został zaimplementowany. TLC ani innego niezależnego model checkera nie uruchomiono w tej iteracji; nie ma dowodu dla 336 slotów i dowolnych parametrów.

**Następny krok:** zdefiniować i sprawdzić zmianę zakresu/wersji kryterium w aktualnym modelu, także przy zaległości i zawieszeniu. Ten brak jest istotny dla W8: sukces po zmniejszeniu zakresu nie może zostać zapisany jako osiągnięcie wcześniejszego celu.

Przed gotowością do produktu pozostają ponadto niezależna weryfikacja, zakres parametrów, koszty obsługi, wygodna obsługa powiązanych konfliktów, pełna semantyka blokad, korekty i trwały zapis. Wynik v0.7 nie zamyka tych kwestii.
