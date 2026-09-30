# GTD — polityka kosztów i operacji łączonych, propozycja v1

Data: 2026-09-15. Status: **wykonany przegląd i rekomendacja do decyzji; nie dodatkowa akceptacja reguł produktu**. Polecenie kontynuacji upoważnia do opracowania tego materiału. Nie traktujemy go jako wyboru wariantów przedstawionych dopiero poniżej.

Źródło reguł: [U1–U7](gtd-ustalenia-v1-2026-09-15.md). Zakres produktu: [karta v1](gtd-karta-decyzji-v1.md). Wyniki modeli: [v0.8](gtd-raport-weryfikacji-v0-8.md), [v0.9](gtd-raport-weryfikacji-v0-9.md), [v0.10](gtd-raport-weryfikacji-v0-10.md).

## Wniosek

Podstawową jednostką pozostaje **jedna kompletna odpowiedź na jedną sprawę w jednym ADMIN**. Liczba przyczyn, pól formularza i kliknięć nie zwiększa kosztu rozstrzygnięcia. Edycja kryterium, rzeczywista obsługa zakończona niepowodzeniem i wieloslotowy pakiet wymagają osobnych reguł; nie wynikają automatycznie z U6.

Rekomenduję małą bazę do pierwszej niezależnej weryfikacji: zwykłe odpowiedzi na pojedyncze sprawy, bez przenoszenia płatności między slotami. Modele edycji, odnowienia i naprawy pakietowej pozostają dostępnymi rozszerzeniami. Ich wykonanie nie zobowiązuje do umieszczenia wszystkich mechanizmów w pierwszym rdzeniu produktu. Nie usuwamy z zatwierdzonego zakresu historii, konfliktów ani zmiany zobowiązań.

## Macierz reguł

„Zatwierdzone” oznacza treść U1–U7; „model” — wykonany wariant; „propozycja” — rekomendację w tym dokumencie. Koszt oznacza wykorzystany czas ADMIN w modelu, nie opłatę pieniężną ani czas procesora.

| Sytuacja | Koszt i skutek w istniejącym modelu | Status | Rekomendacja dla v1 |
| --- | --- | --- | --- |
| Pełna odpowiedź na jedną sprawę celu, także z wieloma przyczynami | 1 ADMIN; zamknięcie po walidacji całości. | Zatwierdzone U4–U6. | Zachować. |
| Odnowienie ograniczonej próby czekania | 1 ADMIN; zamknięcie bieżącej sprawy, dalsza jawna blokada i przyszła reakcja. | Wynik kontynuacji zatwierdzony w U5; szczegółowy protokół i limit 2×T są modelem v0.9. | Zachować osobno warunki W5/W6; nie przenosić małego limitu 2×T do produktu bez decyzji. |
| Pominięcie, przypomnienie, przegląd listy | Nie zamykają sprawy i nie tworzą płatności za rozstrzygnięcie. | U7 zatwierdza brak rozstrzygnięcia; dokładny koszt tych czynności nie został ustalony. | Nie naliczać automatycznie całego ADMIN za kliknięcie. Czas realnego przeglądu uwzględnić w budżecie procesu. |
| Niepoprawna odpowiedź skierowana do obsługi otwartej sprawy | W v0.6–v0.10 zużywa 1 dostępny ADMIN, mimo odmowy. | Założenie modelu, jawnie nierozstrzygnięte w U6. | Oddzielić kontrolę danych przed obsługą od rzeczywiście wykorzystanego slotu — P1 poniżej. |
| Brak dostępnego ADMIN | Brak płatności i brak rozstrzygnięcia; naruszenia nadal powstają. | U6/W3 oraz wykonany mechanizm. | Zachować; nie obiecywać skutecznej naprawy bez dostępnego czasu. |
| Edycja kryterium i późniejsza decyzja | v0.8: 1 ADMIN za edycję i 1 za odpowiedź; edycja sama nie zamyka sprawy. | Wersjonowanie wynika z W8; rozdzielenie operacji i koszt edycji są próbą. | Na początek osobne jawne operacje — P2. Nie naliczać nowego slotu za każde pole. |
| Jedna odpowiedź globalna | W modelu 1 ADMIN; przywrócenie dostępności oraz BUFFER → ADMIN, jeśli końcowy plan i kolejka są wykonalne. | Osobna sprawa zatwierdzona w U1; dokładna odpowiedź globalna niezatwierdzona w U5. | W produkcie wymagać konkretnej zmiany dostępności/planu. Przycisk „napraw” nie może sam przywracać zasobów. |
| Pakiet sprawy globalnej i celu | v0.10: 1 ADMIN na przygotowanie, 1 na zakończenie; obie sprawy zamykają się razem. | Eksperyment; interpretacja U6 wymaga rozstrzygnięcia — P3. | Zachować do porównania; poza pierwszą bazą niezależnego sprawdzenia. |
| Anulowanie przygotowanego pakietu | Bez dodatkowej płatności za anulowanie, pierwszy koszt pozostaje; nowy pakiet wymaga dwóch nowych płatności. | Założenie v0.10. | Jeśli wybierzemy pakiety, koszt realnie wykorzystany pozostaje, bez kredytu na inną propozycję. |
| Zakończenie starym identyfikatorem pakietu | Zamknięta sprawa: brak obsługi. Nadal otwarta sprawa w ADMIN: ponowna próba może kosztować 1 mimo odmowy. | Zachowanie v0.10, nie projekt ponowień aplikacji. | Techniczne ponowienie tego samego żądania nie powinno być nową sesją obsługi — P1 i etap trwałego zapisu. |

## Trzy konkretne decyzje do podjęcia

### P1. Nieudana i przerwana obsługa

**Rekomendacja:** koszt przypisujemy do wykorzystanego slotu obsługi. Zakończenie bez rozstrzygnięcia nie zwraca zużytego czasu i nie daje częściowego kredytu. Nowa sesja wymaga nowego slotu. Kontrola brakującego pola przed rozpoczęciem obsługi, anulowanie szkicu i techniczne ponowienie żądania nie są automatycznie nową sesją ADMIN.

Alternatywa: każda próba wysłania odpowiedzi kosztuje cały slot, jak uproszczony silnik. To prostsze do liczenia, ale wiąże budżet z błędami formularza i ponowieniami zamiast z pracą człowieka. Nie rekomenduję tego jako zachowania produktu.

Przykład: człowiek wykorzystał zaplanowany przegląd, ale nie uzyskał potrzebnej informacji. Zapisujemy wykorzystanie czasu oraz nadal otwartą sprawę. Jeśli tylko otworzył ekran i aplikacja wykryła brak pola, samo to nie konsumuje całego slotu.

Do wykonania przed rdzeniem: określić zdarzenie rozpoczęcia obsługi i jej identyfikator; kontrolę wstępną odróżnić od walidacji stanu przy zapisie. Brak częściowego kredytu nie oznacza obowiązku twierdzenia, że każda przerwana czynność trwała pełne 30 minut — długość slotu nadal nie została zatwierdzona. Pierwsza wersja może rozliczać zajęty slot bez szczegółowego stopera.

### P2. Edycja zakresu z decyzją

**Rekomendacja na początek:** zachować model v0.8: jawna wersjonowana edycja oraz osobne rozstrzygnięcie. Łączny koszt dwóch zaakceptowanych operacji wynosi 2 ADMIN. Jedna edycja może zmieniać kilka pól kryterium. Interfejs powinien pokazać łączny koszt przed rozpoczęciem.

Alternatywa: jedna atomowa edycja i odpowiedź w 1 ADMIN, jeśli całość dotyczy jednej sprawy. To może być prostsze dla człowieka, ale nie zostało wykonane ani sprawdzone. Wymaga jednoczesnego sprawdzenia wersji, przydziału, planu, wszystkich przyczyn i dowodu sukcesu. Nie można przypisać temu wariantowi wyników v0.8.

Koszt rekomendowanego wariantu jest konserwatywny i może okazać się uciążliwy. To decyzja o ograniczeniu pierwszej implementacji, nie twierdzenie, że dwie czynności zawsze wymagają dwóch sesji w rzeczywistym świecie. Wybór nie jest jeszcze zatwierdzony.

### P3. Dwie sprawy zamykane wspólnie

U6 mówi: „Nie stosuje się częściowego rozliczania kosztu decyzji między slotami”. v0.10 zachowuje koszt pierwszego slotu i później przypisuje go do zamknięcia sprawy globalnej. Nie przenosi ułamków jednostki ani kredytu na inną sprawę, ale **przenosi opłaconą obsługę do późniejszego rozstrzygnięcia**. Poprawny licznik dwóch jednostek nie rozstrzyga zgodności tej semantyki z U6. Wcześniejsze określenie v0.10 jako zgodnego z kosztem jednej jednostki na sprawę nie wystarcza do uznania całego protokołu za zatwierdzony.

| Wariant | Korzyść | Koszt i ograniczenie |
| --- | --- | --- |
| Osobne pełne rozstrzygnięcia — rekomendowana baza pierwszej weryfikacji | Każda sprawa zamyka się w swoim jednym ADMIN; brak zapamiętanej płatności. | Może wymagać dodatkowych decyzji. Jeśli dwie sprawy wzajemnie blokują rozwiązanie, trzeba wskazać realną ścieżkę albo uczciwie pokazać brak rozwiązania. |
| Jawny wyjątek dla pakietu v0.10 | Jedna deklaracja całości i atomowa zmiana; może usunąć potrzebę dodatkowego zawieszenia. | Dwa ADMIN i stan pomiędzy nimi, unieważnienia, stracony koszt, trudniejsza trwałość. Wymaga doprecyzowania U6. |
| Dwie sprawy za jeden ADMIN | Mniej czasu obsługi w modelu. | Zmienia zaakceptowaną jednostkę kosztu; niewykonany wariant. Nie rekomenduję ukrytego rabatu. |

Wariant osobny nie jest obietnicą, że każda konfiguracja da się naprawić w dwóch slotach. Pakiet v0.10 również nie daje gwarancji naprawy: niepowiązana zaległa sprawa może nadal blokować wynik. Nie kasujemy jej terminu, żeby uzyskać wykonalność.

## Proponowana granica pierwszego rdzenia

| Obszar | Proponowana granica | Co pozostaje później lub wymaga decyzji |
| --- | --- | --- |
| Kolejka | Jedna sprawa celu, jedna globalna, wiele przyczyn, cztery wyniki celu, swobodny wybór z rekomendacją EDF. | Progi przypomnień i przeglądów. |
| Zobowiązania | Jeden przydział, jawne zawieszenie/porzucenie, kontrolowane wznowienie. | Parametry docelowe i pełne zachowanie kalendarza. |
| Zakres i sukces | Niezmienna historia kryteriów i dowodów; oddzielna edycja, jeśli wybrano P2. | Atomowa edycja z rozstrzygnięciem oraz korekty zakończonego celu. |
| Konflikty | Konkretna deklaracja dostępności, kontrola wykonalności, jawna redukcja zobowiązań przez zawieszenie/porzucenie. | Ogólna optymalizacja planu, zmiana Q aktywnego przydziału, pakiety wielu celów. Nie uznajemy symbolicznego `restore` za kompletną implementację. |
| Q i plan | Bez zmiany Q istniejącego przydziału; zachowanie historycznych terminów i praw do czasu. | Wybór nowego Q dla przyszłych zobowiązań i przeplanowanie wymagają specyfikacji; nie obchodzimy tego zmianą identyfikatora celu. |
| Koszt | Jedna zakończona sprawa na ADMIN; reguła nieudanej sesji zgodnie z wybranym P1. | Pakiety z przeniesieniem opłaconej obsługi tylko po rozstrzygnięciu P3. |

Jest to propozycja ograniczenia mechanizmów pierwszego rdzenia, nie zmiana zatwierdzonego zakresu produktu. Historia i wymagania W1–W8 pozostają. Korekty, trwałość i restart wymagają osobnego projektu przed implementacją.

## Audyt istniejących wyników

Odczytano zapisane JSON i sprawdzono SHA-256 wszystkich wskazanych w nich źródeł. Poniższe przykłady mają fazę 0 i Q=(1,1,1). To audyt istniejących śladów, **bez ponownego uruchomienia eksploratorów i bez nowych wyników weryfikacji modelu**.

| Źródło i scenariusz | Zaobserwowany ślad | Wniosek |
| --- | --- | --- |
| v0.8 `success_after_reduction` | ADMIN t=4 i t=9; sprawa zamknięta t=9. | Koszt edycji i odpowiedzi jest oddzielny. |
| v0.8 `stale_success` | ADMIN t=4, odmowa z ADMIN t=9, zamknięcie z ADMIN t=14. | Błędna wersja także zużywa slot w obecnym modelu. |
| v0.9 `renew_overdue` | Jeden ADMIN i zamknięcie t=19. | Ograniczona próba jest jedną odpowiedzią, nie dodatkową edycją przed decyzją. |
| v0.9 `invalid_basis` | ADMIN i odmowa t=4. | Brak podstawy nie daje rozstrzygnięcia, ale zużywa slot. |
| v0.10 `resume` | Przygotowanie t=24; druga płatność i oba zamknięcia t=29; dodatkowy wpis `receipt`. | Pakiet kosztuje 2, nie 3. Wcześniejszy ADMIN t=4 dotyczył zawieszenia w przygotowaniu scenariusza. |
| v0.10 `invalid_answer` | Płatności t=24 i t=29, przerwanie bez zamknięcia. | Niepoprawny pakiet może zużyć 2 sloty. |
| v0.10 `bad_coverage` | ADMIN i odmowa t=19, bez powstania pakietu. | Nawet odrzucenie przygotowania kosztuje w modelu. |
| v0.10 `cancel` | Przygotowanie i anulowanie t=19; ponowna próba z odmową kosztuje ADMIN t=24. | Samo anulowanie nie kosztuje dodatkowo; cały ten scenariusz kosztuje jednak 2 przez późniejsze ponowienie. |

Koszt rzeczywisty wyliczamy z `history`: suma `units` dla `kind == "administration"` i bez `receipt == True`. Trzeba wydzielić czas badanej operacji od wcześniejszego przygotowania scenariusza. Liczba zamkniętych spraw nie jest licznikiem całego czasu obsługi.

## Stan zakończenia tego kroku

Wykonano porównanie, tabelę kosztów, trzy konkretne rekomendacje oraz propozycję granic rdzenia. **Etap 2 ma gotowy materiał decyzyjny; polityka P1–P3 nie jest jeszcze zbiorczo zatwierdzona.** Kolejny krok techniczny może ruszyć bez zakładania takiej akceptacji: niezależne sprawdzenie uzgodnionej semantyki pojedynczej sprawy według [planu weryfikacji](gtd-plan-niezaleznej-weryfikacji-v1.md).
