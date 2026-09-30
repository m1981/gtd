# GTD — raport weryfikacji v0.9

Data: 2026-09-15. **Wykonano ograniczone odnowienie blokady z zachowaniem historii oczekiwania, pracy i postępu.** Jest to kolejny krok modelu weryfikacyjnego, nie implementacja aplikacji.

## Stan repozytorium i odtworzenie

Przed rozszerzeniem zapisano ukończone iteracje do v0.8, uzgodnienia i roadmapę w commicie `4d79898` (`Add verified GTD models through v0.8 and accepted process rules`). Istniejące wcześniej usunięcie archiwum ZIP pozostawiono poza commitem.

Odtworzono v0.8 do osobnego pliku; porównanie całych struktur JSON nie wykazało rozbieżności. Wcześniejsze moduły i wyniki zachowano. Nowy kod to `check_model_v0_9.py`; wykorzystuje niezmieniony silnik poprzednich iteracji.

## Wynik sprawdzeń

| Sprawdzenie | Wynik | Rzeczywisty zakres |
| --- | --- | --- |
| Nowe scenariusze | 165 przeszło | 15 rodzajów × wszystkie fazy T=5/6 dla Q=(1,1,1)/(2,1,1). |
| Regresja na Model v0.9 | 455 przeszło | 169 ciał scenariuszy v0.6, 143 v0.7 i 143 v0.8, uruchomionych z nową klasą. |
| Drzewo odpowiedzi | 416 przebiegów końcowych, 1371 kroków | Stała początkowa blokada w każdej z pięciu faz, następnie 12 slotów. Każda otwarta sprawa i zadeklarowane odpowiedzi: zwykła kontynuacja, odnowienie, niepoprawne odnowienie, zawieszenie, porzucenie, sukces, odpowiedź globalna lub brak odpowiedzi. |
| Nietrywialność | 60 zaakceptowanych odnowień w drzewie | Sprawdzany wariant rzeczywiście wykonuje się, nie jest zawsze odrzucany. |
| Granice | 3 przypadki przeszły | Odnowienie dokładnie w terminie reakcji, odrzucenie starej wersji i odrzucenie zerowego okna reakcji. Ślady w JSON. |
| Mutacje | 6 wykrytych | Celowe naruszenia tych samych przejść i inwariantów. |

Nowe scenariusze obejmują odnowienie po spóźnieniu, cztery kolejne odnowienia, zbieg z oceną strategii, ignorowanie próby, odblokowanie i dalszą pracę, trzy wyniki kończące oczekiwanie, globalny konflikt, utratę ADMIN, zmianę zakresu podczas oczekiwania oraz brak podstawy, niepoprawny czas, brak oceny strategii i brak potwierdzenia zaległości.

Wszystkie nowe scenariusze i drzewo sprawdzają brak naruszeń terminu pracy niedotkniętego celu 2. Regresja obejmuje wcześniejsze zachowania kolejki, wznowienia i wersjonowania. Nie jest to ponowne wykonanie wszystkich starych drzew eksploracji na nowym modelu ani pełny graf wspólnych stanów.

## Konkretne wyniki

### Cztery próby, jeden historyczny początek blokady

`repeated_renewal`, faza 0: blokada zaczyna się w t=0. Cztery odnowienia zapisano w t=4, 9, 14 i 19. Kolejne końce prób to 14, 19, 24 i 29. Poprzednie próby są zamknięte jako odnowione, a pierwotny początek pozostaje 0.

Cel nadal jest zablokowany. Przydział nadal ma D=5 i pozostaje niewykonany, z zachowanym naruszeniem. Zgoda na oczekiwanie nie została przedstawiona jako praca ani jako odnowienie terminu pracy.

### Brak decyzji nie kończy próby automatycznie

`ignored_trial`, faza 0: próba przyjęta w t=4 ma koniec 14. W t=25 nadal widoczna jest blokada i nierozstrzygnięta sprawa, a terminy reakcji i pracy mają zapisane naruszenia. Przypomnienia nie zmieniły żadnego z tych terminów.

Wynik nie oznacza spełnienia terminowej obsługi W7 przez człowieka. Pokazuje zachowanie danych i reakcję systemu przy jej braku.

### Oczekiwanie nie zastępuje oceny strategii

Gdy termin oceny strategii celu 0 wynosi 2, odpowiedź na blokadę musi także zawierać podstawę nowej strategii, warunek jej zakończenia i ograniczony okres oceny. W pozytywnym przebiegu z fazy 0 w t=4 przyjęto nową ocenę do t=104, zachowując datę ostatniego postępu jako brak potwierdzenia. Kolejne odnowienia blokady nie przesuwały ponownie tego E.

Odpowiedź z samą podstawą czekania, ale bez wymaganej podstawy strategii, została odrzucona. Są to dwa różne uzasadnienia, mimo że mieszczą się w jednej kompletnej odpowiedzi na sprawę.

### Granica terminu

W osobnym przypadku pierwsza próba kończy się w t=9; obowiązek reakcji również ma termin 9. Płatne odnowienie ukończone dokładnie w t=9 jest terminowe dla tej reakcji. Nie usuwa wcześniejszego naruszenia D przydziału. Próba z reakcją dopiero w chwili końca została odrzucona jako pozbawiona okna obsługi.

### Konflikt pojemności pozostaje odrębną sprawą

Odnowienie zachowuje status BLOKADA, istniejącą porcję i rezerwacje. Może zostać opłacone w dostępnym ADMIN mimo globalnego konfliktu, ale nie zamyka go i nie uprawnia do przyjęcia nowego zobowiązania. Po utracie całego ADMIN żadne kolejne odnowienie nie wykonuje się bez kosztu.

Model nadal prognozuje bieżącą kolejkę, nie wszystkie przyszłe automatyczne reakcje. Zbyt mały budżet może więc ujawnić się później jako konflikt. Nie uznajemy samego ustawienia terminu za gwarancję jego obsługi.

## Mutacje

| Celowy błąd | Wykryta własność | Długość śladu |
| --- | --- | ---: |
| Odnowienie zeruje początek blokady | `block_start_preserved` | 4 |
| Odnowienie przesuwa D przydziału | `immutable_job_identity` | 19 |
| Odnowienie usuwa naruszenia | `append_only_breaches` | 19 |
| Odnowienie ustawia GOTOWY mimo przeszkody | `renewal_preserves_blocked_status` | 4 |
| Przyjęcie próby bez podstawy | `waiting_requires_basis_and_exit` | 4 |
| Pominięcie wymaganej podstawy strategii | `strategy_requires_separate_basis` | 4 |

W JSON są parametry reprodukcji, wejścia i pełna historia każdego kontrprzykładu. Wykrywanie mutacji pokazuje czułość wybranych sprawdzeń, nie niezależną certyfikację eksploratora.

## Pokrycie W1–W8

| Własność | Znaczenie v0.9 |
| --- | --- |
| W1 | Kolejne próby i stare rekordy zachowane; początek blokady, daty i naruszenia nie są nadpisywane. |
| W2 | Trwała przeszkoda pozostaje jawną BLOKADĄ; odblokowanie prowadzi do UZUPEŁNIENIA i wymaga kontynuacji. |
| W3 | Każde odnowienie wymaga ADMIN, nie przenosi praw do czasu i nie naprawia globalnego konfliktu. Pełne prognozowanie przyszłych reakcji pozostaje luką. |
| W4 | Nie zmienia się stary przydział ani D; niedotknięty cel dotrzymuje terminów w badanych przebiegach. |
| W5 | Wykonano jawne ograniczone odnowienie z podstawą, reakcją, warunkiem wyjścia i końca. Historia całego oczekiwania pozostaje. |
| W6 | Podstawa czekania nie zastępuje podstawy strategii; odnowienia nie tworzą dowodu postępu. |
| W7 | Reakcja i przekroczenie granicy tworzą przyczyny w jednej sprawie; brak odpowiedzi pozostaje naruszeniem. |
| W8 | Próba zachowuje wersję, w której ją przyjęto; odnowienie wymaga aktualnej wersji. Zmiana zakresu nie przepisuje wcześniejszych prób. |

## Granice i następny krok

Ograniczenie pojedynczej próby do 2×T jest parametrem małej weryfikacji, nie zatwierdzoną granicą produktu. Podstawy i warunki są symbolicznymi deklaracjami. Nie dowiedziono prawdziwości prognoz, skuteczności działań ani końca całego oczekiwania: człowiek może wielokrotnie jawnie odnawiać skończone próby.

Nie uruchomiono niezależnego model checkera ani pełnego przeszukania wszystkich przeplotów. Nie ma dowodu dla produkcyjnych 336 slotów. Rdzeń aplikacji, zapis, korekty i interfejs nadal pozostają przed nami.

Zaplanowaną ścieżkę ograniczonego odnowienia wykonano i sprawdzono w opisanym zakresie. **Następny krok:** dopracować jedną kompletną operację naprawy konfliktu pojemności powiązanego ze sprawą celu, z jawnym kosztem administracji i zachowaniem terminów. Poprzednie raporty wykazały, że wymaganie osobnej edycji, ponownego zawieszenia i odpowiedzi globalnej bywa nadmiernie kosztowne. Nie należy naprawiać tego przez wymazanie naruszeń lub darmową administrację.
