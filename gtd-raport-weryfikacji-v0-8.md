# GTD — raport weryfikacji v0.8

Data: 2026-09-15. **Wykonano zmianę zakresu i wersji kryterium w aktualnym modelu**, w tym przy zaległości, blokadzie i zawieszeniu. Dodano wykonywalny raport sukcesów rozdzielający wersje. Produkt nadal nie jest zaimplementowany.

## Wynik

Przed rozwinięciem odtworzono v0.7 do osobnego pliku i porównano całe struktury JSON: brak rozbieżności. Zachowano wszystkie wcześniejsze źródła i wyniki. Nowy plik `check_model_v0_8.py` korzysta z ich niezmienionych modułów.

| Sprawdzenie | Wynik | Zakres |
| --- | --- | --- |
| Nowe scenariusze | 143 przeszły | 13 rodzajów × wszystkie fazy T=5/6 dla Q=(1,1,1)/(2,1,1). |
| Regresja na klasie Model v0.8 | 312 przeszło | 169 ciał scenariuszy v0.6 i 143 ciała scenariuszy v0.7, z nową klasą modelu. |
| Drzewo edycji i odpowiedzi | 2425 przebiegów końcowych, 4205 kroków | Pięć faz, ustalone zawieszenie i otwarcie przeglądu, potem 12 slotów. W każdym ADMIN wszystkie otwarte sprawy, zmniejszenie/zwiększenie zakresu, nieaktualna edycja, cztery odpowiedzi, nieaktualny dowód i brak odpowiedzi. |
| Osiągalność w drzewie | 530 zaakceptowanych edycji i 265 przejść sukcesu | Kontrola, że badane operacje faktycznie się wykonują; nie są wszystkie odrzucane. |
| Przypadki graniczne | 3 przeszły | Częściowa stara porcja bez przeniesienia kredytu do nowej, nieaktualna kontynuacja, odmowa edycji zakończonego celu. Każdy ma ślad w JSON. |
| Mutacje | 6 wykrytych | Celowe błędy w tych samych przejściach, wykrywane przez inwarianty i raport wersji. |

Scenariusze obejmują sukces po zmniejszeniu, zwiększenie zakresu, nieaktualny dowód, powtórne edycje, nieaktualną lub niepoprawną edycję, odmowę przy konflikcie, zachowanie postępu starej wersji, zmianę zaległego lub zablokowanego celu oraz edycję, osiągnięcie i wznowienie celu zawieszonego.

Są to ograniczone scenariusze i jedno drzewo wyborów o stałym przygotowaniu. Nie wykonano pełnego grafu stanów ani wszystkich przeplotów zdarzeń zewnętrznych. Regresja ciał scenariuszy nie oznacza powtórzenia wszystkich wcześniejszych eksperymentów eksploracyjnych na nowej klasie.

## Najważniejsze zachowania

### Sukces mniejszego zakresu nie staje się sukcesem starego

`success_after_reduction`, Q=(1,1,1), faza 0: w t=4 zmieniono zakres z 10 na 5 deklarowanych jednostek. W t=9 osobna odpowiedź potwierdza wersję 2. Raport zawiera:

| Wersja | Zakres | Wynik zapisu |
| --- | ---: | --- |
| 1 | 10 | Zastąpiona, bez dowodu sukcesu. |
| 2 | 5 | Osiągnięta, z dowodem wersji 2. |

Dowód wersji 1 nie zamyka celu w wersji 2. Ponowne zmniejszenie do wersji 3 zachowuje oba wcześniejsze rekordy. Postęp przypisany wersji 1 nie jest przedstawiany jako dowód postępu wersji 2.

### Zaległość jest jawnie odwoływana, a nie przedstawiana jako wykonana

`backlog_revision`, faza 0: wykonawca pomija pracę celu 0, pozostałe cele wykonują swoje sloty. D=5 zostaje przekroczony i zapisany. W t=9 edycja jawnie odwołuje niewykonaną część starego przydziału, tworzy przydział wersji 2 i pozostawia cel w UZUPEŁNIENIU. Pierwotny D, naruszenie i przyczyna zaległości pozostają. Stary przydział nie otrzymuje statusu wykonanego.

Osobny przypadek Q=2 zachowuje jedną wykonaną jednostkę w odwołanym przydziale starej wersji; nowy przydział zaczyna od 0. Zmiana kryterium nie tworzy pracy ani postępu.

### Zawieszenie i blokada nie znikają przy edycji

Zmiana kryterium zawieszonego celu zachowuje rekord zawieszenia, datę przeglądu i brak przydziału pracy. Późniejsze wznowienie dotyczy tej samej tożsamości, ale nowej wersji kryterium i nowego przydziału. Jeśli istnieje konflikt globalny, wznowienie wymaga jego jawnej naprawy zgodnie z v0.7.

Zmiana zablokowanego celu zachowuje BLOKADĘ i jej historię. Nie jest dowodem usunięcia przeszkody. Dla aktywnych celów przy nierozwiązanym globalnym konflikcie edycja odnawiająca obietnicę pracy jest odrzucana.

### Koszt zachowania dawnych terminów

Edycja nie zamyka sprawy; dopisuje przyczynę do istniejących, z zachowaniem najwcześniejszego terminu. W przykładzie sukcesu z fazy 0 termin sprawy wynosi 6, a po edycji w t=4 następny ADMIN kończy się dopiero w t=9. Model pokazuje spóźnienie i konflikt administracji. Nie usuwa kontrprzykładu przez odnowienie terminu.

To ograniczenie roboczego protokołu „płatna edycja, potem osobne rozstrzygnięcie”. Jest bezpieczny dla historii, ale może być kosztowny w użytkowaniu. Zintegrowana odpowiedź obejmująca zmianę zakresu i dalsze zobowiązanie wymaga osobnego dopracowania; nie przedstawiamy jej jako już wykonanej lub zatwierdzonej.

## Mutacje

| Błąd | Wykrycie | Sloty do wykrycia |
| --- | --- | ---: |
| Edycja usuwa poprzednie kryterium | `immutable_criterion_versions` | 4 |
| Edycja usuwa naruszenia | `append_only_breaches` | 9 |
| Edycja odnawia datę postępu | `work_is_not_progress` | 4 |
| Edycja automatycznie zamyka sprawę | `revision_is_not_case_resolution` | 9 |
| Raport przypisuje sukces wszystkim wersjom | `success_attributed_to_exact_version` | 9 |
| Aktywna edycja ignoruje konflikt pojemności | `revision_requires_resolved_capacity` | 4 |

Każdy wynik ma ślad, parametry reprodukcji, historię i raport wersji. To sprawdzenie czułości wybranych własności, nie niezależna certyfikacja eksploratora.

Przy przygotowaniu testów poprawiono założenia scenariuszy: prośba tworzona w ADMIN bez odpowiedzi mogła zużyć jedyną szansę terminowej obsługi; zaległa praca mogła zostać wykonana w drodze do edycji; księga niezależnych celów prawidłowo zmieniała się podczas edycji zawieszonego celu. Scenariusze pozytywne ustawiono zgodnie z badanym warunkiem, a negatywne przypadki konfliktu i spóźnienia zachowano. Sprawdzanie nie wymaga zatrzymania pracy innych celów.

## Pokrycie i granice

| Własność | Przyrost v0.8 | Ograniczenie |
| --- | --- | --- |
| W1 | Niezmienne kryteria, stare przydziały, daty i naruszenia podczas edycji. | Brak korekt i trwałego zapisu. |
| W2 | Nowa wersja aktywnego celu wymaga dalszej ścieżki; edycja nie domyka jej automatycznie. | Brak pełnej struktury wielu projektów i rzeczywistej przerwanej edycji. |
| W3 | Zmiana aktywnej obietnicy sprawdza dostępność i konflikt, zachowuje Q oraz rezerwacje. | Nie badano zmiany Q i ogólnego przeplanowania. |
| W4 | Częściowa praca nie przechodzi do nowego przydziału, a naruszenie starego D pozostaje. Niezakłócony cel 2 dotrzymuje terminów w nowych scenariuszach i drzewie. | Nie dowód ogólnej żywotności. |
| W5 | Edycja nie usuwa blokady ani historii oczekiwania. | Pełne odnowienie ograniczonej próby oczekiwania nadal wymaga modelu. |
| W6 | Edycja nie jest postępem; raport rozdziela dowody postępu między wersjami. | Dowody są deklaracjami, bez zewnętrznej weryfikacji. |
| W7 | Przyczyny i terminy pozostają; przyjęta edycja nie zamyka sprawy. | Dwa etapy mogą przeciążyć administrację. Koszt tego protokołu jest założeniem próby. |
| W8 | Sukces wymaga właściwej wersji; raport nie przypisuje osiągnięcia mniejszego zakresu staremu. | Brak korekty historycznego sukcesu i edycji zakończonego celu. |

Nie uruchomiono TLC ani innego niezależnego model checkera. Nie wykazano poprawności dla 336 slotów, dowolnych parametrów i wszystkich sekwencji zdarzeń. Wartości `target` są przykładową etykietą zakresu, a nie automatycznym sprawdzeniem spełnienia kryterium w świecie rzeczywistym.

## Dalsza praca

Zaplanowany krok zmiany zakresu wykonano w opisanym zakresie. **Bramka do budowy produktu nadal nie jest spełniona.** Aktualna pełna lista etapów znajduje się w [roadmapie](ROADMAP.md).

**Następny konkretny krok:** domknąć ograniczoną próbę oczekiwania na blokadę — jawne odnowienie z podstawą, warunkiem końca i terminem, bez zerowania całego czasu blokady ani historii braku postępu. To najbliższa brakująca ścieżka W5 we wspólnym modelu.
