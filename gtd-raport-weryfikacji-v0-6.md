# GTD — raport weryfikacji v0.6

Data: 2026-09-15. **Model dostosowano do zaakceptowanych U1–U7 w opisanym poniżej zakresie.** Nie jest to gotowa aplikacja ani pełny dowód poprawności procesu.

## 1. Co zmieniono

Wspólna sprawa celu zawiera wiele niezmiennych przyczyn. Jej termin może się skrócić po nowej przyczynie, ale nie wydłużyć. Jedna kompletna odpowiedź w jednym slocie ADMIN zamyka całość. Model wykonuje cztery wyniki: kontynuację, zawieszenie, porzucenie i sukces z dowodem wersji.

Użytkownik może wybrać dowolną otwartą sprawę. EDF pozostaje rekomendacją i narzędziem oceny wykonalności kolejki. Pominięcie, oczekiwanie na informację i przypomnienie nie zamykają sprawy ani nie zmieniają terminu. Otwarta sprawa nie zatrzymuje niezależnej pracy. Globalny konflikt nadal uniemożliwia przyjęcie nowego zobowiązania; sprawdzono także pozytywną aktywację czwartego celu, aby odmowa nie była pozornym wynikiem funkcji odrzucającej wszystko.

Nowy plik `check_model_v0_6.py` korzysta z zachowanego kodu struktur i planera v0.4/v0.5. Cały nowy kod jest po angielsku. Oryginalne wyniki pozostawiono bez nadpisywania.

## 2. Odtworzenie i wynik

Przed zmianą odtworzono v0.5 do osobnego pliku i porównano całe struktury JSON: **brak rozbieżności**, również w śladach. Odtworzenie obejmowało 50 scenariuszy, 1535 przebiegów prefiksowych i 7 mutacji v0.5. Nie uznajemy historycznych wyników za sprawdzenie nowych reguł.

| Sprawdzenie v0.6 | Wynik | Dokładny zakres |
| --- | --- | --- |
| Scenariusze wspólnego modelu | 169 przeszło | 15 rodzajów scenariuszy, Q=(1,1,1)/(2,1,1), każda początkowa faza. Dwa rodzaje aktywacji mają dodatkowy FREE, zatem T=6/7 zamiast 5/6. |
| Prefiksy zdarzeń | 1545 przebiegów, 20355 kroków | Wszystkie dopuszczone trzyzdarzeniowe prefiksy w pięciu fazach, następnie 12 kroków bez nowych zdarzeń i odpowiedzi. Zdarzenia dotyczą celów 0/1, utrata czasu celu 0 lub ADMIN; cel 2 pozostaje gotowy. |
| Drzewo wyborów użytkownika | 1523 przebiegi końcowe, 3828 kroków | Dwa ustalone zdarzenia: koniec projektu celu 0 i prośba o decyzję celu 1; następnie 11 slotów. W każdym ADMIN wszystkie otwarte sprawy × cztery odpowiedzi celu lub odpowiedź globalna, niepełna odpowiedź oraz brak odpowiedzi. Pięć faz początkowych. |
| Nietrywialny wybór kolejki | 228 zaakceptowanych odpowiedzi poza początkiem EDF | Osiągnięte w powyższym drzewie; model faktycznie obsługuje późniejsze sprawy. |
| Planer we wspólnym modelu | 183 kroki gotowych celów | Wszystkie wzorce planu w odwiedzonych stanach: 371 dopuszczeń, 1375 odmów. Kontynuowano deterministycznie jednym dopuszczonym wzorcem. |
| Pominięcie pracy przez człowieka | 11 przebiegów | Cykl bez pracy, potem dwa cykle wykonania; trzy stare przydziały zakończone późno z zachowaniem D i naruszeń. |
| Granice | Przeszły | Częściowe Q, praca dokładnie w D, odpowiedź dokładnie w terminie, ponowne otwarcie, nowa przyczyna podczas przygotowanej odpowiedzi, oddzielny dowód postępu i brak darmowej naprawy pojemności. |
| Mutacje | 10 wykrytych | Te same scenariusze i inwarianty z celowo zmienioną regułą. |

Liczby kroków dotyczą faktycznie wykonanych przejść w drzewach; nie są liczbami unikalnych krawędzi grafu stanów. Nie sumujemy ich ze starym pełnym grafem planera jako jednej wspólnej weryfikacji.

Prefiksy zdarzeń i drzewo wyborów to **dwa osobne ograniczone eksperymenty**. Nie wyliczono wszystkich przeplotów dowolnych zdarzeń i wszystkich odpowiedzi. Nie zastosowano redukcji stanów ani analizy cykli wspólnego modelu. Nie wykazano bezwarunkowego braku zagłodzenia decyzji.

## 3. Konkretne przebiegi i konsekwencje

### Jedna odpowiedź zamyka wszystkie przyczyny

`merged_recovery`, Q=(1,1,1), faza 0: koniec projektu, blokada, przekroczenie B, zaległość i odblokowanie tworzą jedną sprawę celu 0, z czterema przyczynami. Najwcześniejszy termin sprawy pozostaje 6. Jedna odpowiedź w slocie kończącym się w t=14 zamyka całość i ustala pracę. Stary przydział z D=5 zostaje wykonany w t=16. Naruszenie nie znika. Osobny globalny konflikt pozostaje widoczny do własnej odpowiedzi.

Niepełna odpowiedź w `partial_answer` nie zamyka sprawy i nie ustawia GOTOWEGO celu. Kolejna, kompletna odpowiedź przechodzi w jednym ADMIN. Nie ma pozostałości osobnych spraw blokady czy uzupełnienia, które blokowały wcześniejszy model.

### Starsza sprawa może pozostać zaległa bez paraliżu

`later_selection`, faza 0: sprawa celu 0 z terminem 9 pozostaje otwarta do końca przebiegu w t=29. Cztery późniejsze sprawy celu 1 zostają rozstrzygnięte w t=14, 19, 24 i 29. Data starszej sprawy się nie zmienia; widok przeglądu nadal pokazuje ją jako zaległą. Cel 2 nie ma naruszenia terminu pracy.

To nie jest dowód terminowego rozstrzygnięcia celu 0. Jest to odtwarzalny przykład świadomie zaakceptowanej granicy: system zachowuje zobowiązanie i naruszenie, ale nie wymusza decyzji człowieka.

### Naprawa konfliktu i rzeczywiste przyjęcie celu

`capacity_and_admission`, faza 0, T=6: utrata dostępności otwiera globalny konflikt. Próba przyjęcia celu przy wolnym FREE jest odrzucona. W t=11 człowiek zawiesza dotknięty cel; sama ta decyzja nie zamyka konfliktu globalnego. Następnie w t=17 potwierdza testowy wariant naprawy dostępności i budżetu administracji. Kolejna aktywacja przechodzi, a nowy cel otrzymuje pracę w terminie w badanym horyzoncie.

Przy utracie wszystkich slotów ADMIN decyzji nie da się wykonać bez kosztu. `lost_admin_recovery` najpierw zapisuje zewnętrzny fakt odzyskania dostępności, następnie opłaca odpowiedzi. To oddziela zmianę świata od jawnego rozstrzygnięcia konfliktu.

### Przypomnienie i granica atomowej odpowiedzi

Naprzemienne „przypomnij” i „czekam na informację” nie zmieniają przyczyn, ich terminów ani statusu sprawy. Przegląd uwzględnia zaległość także wtedy, gdy kolejne przypomnienie ma przyszłą datę.

Nowa przyczyna dodana na początku slotu unieważnia odpowiedź pokrywającą tylko poprzedni zestaw. Nie wykonuje się częściowej zmiany zobowiązania. Przyczyna powstała z kontroli po zakończeniu poprawnej odpowiedzi otwiera nową sprawę, zachowując zamknięty rekord. To jawnie przyjęta kolejność techniczna, nie obsługa rzeczywistej współbieżności produktu.

## 4. Mutacje i ślady

| Mutacja | Wykryta własność | Sloty do wykrycia |
| --- | --- | ---: |
| Każda przyczyna tworzy osobną sprawę | `one_open_case` | 4 |
| Grupowanie odnawia terminy starych przyczyn | `immutable_cause_deadlines` | 4 |
| Przypomnienie odnawia termin | `immutable_cause_deadlines` | 2 |
| Niepełna odpowiedź zamyka sprawę | `answer_covers_all_causes` | 14 |
| System wymusza pierwszą sprawę EDF mimo wyboru użytkownika | `user_selection_respected` | 14 |
| Obsługa poza ADMIN | `administration_uses_reserved_slot` | 5 |
| Otwarta kolejka zatrzymuje niezależną pracę | `independent_ready_work_continues` | 7 |
| Zawieszenie usuwa wcześniejsze naruszenia | `append_only_breaches` | 14 |
| Sukces akceptuje dowód niewłaściwej wersji | `versioned_success` | 14 |
| Aktywacja ignoruje globalny konflikt | `admission_requires_resolved_capacity` | 2 |

Każdy wynik zawiera parametry reprodukcji, ślad wejść, wybraną/rekomendowaną sprawę, wykonawcę slotu i pełny stan z historią. Dawna mutacja `reverse_edf` nie została przeniesiona jako błąd: wybór innej sprawy jest teraz prawidłowym zachowaniem. Błędem jest wymuszenie kolejności wbrew wyborowi.

W trakcie pierwszego uruchomienia poprawiono błąd inicjalizacji dodatkowego FREE: wydłużono plan, ale początkowo nie wydłużono listy dostępności. Po poprawce cały zestaw wykonano ponownie. Nie ograniczono testów aktywacji, by ominąć problem.

## 5. Mapowanie W1–W8 i U1–U7

| Własność | Wykonane sprawdzenie | Granica |
| --- | --- | --- |
| W1 / U1–U2 | Historia dopisywana, stare Q/D/tożsamości niezmienne, zamknięte rekordy niezmienne; widok przeglądu obejmuje statusy i otwarte sprawy. | Bez trwałego zapisu, korekt, restartu i kompletnego harmonogramu przeglądów. |
| W2 / U3–U5 | Ostatni projekt i odblokowanie prowadzą do UZUPEŁNIENIA; kompletna odpowiedź ustala dalszą ścieżkę albo kończy zobowiązanie. | Jeden symboliczny projekt; brak przerwanej sesji edycji i pełnego wznowienia. |
| W3 / U6–U7 | Obsługa wyłącznie w ADMIN, jedna jednostka na próbę, kolejka i konflikt globalny, negatywna oraz pozytywna aktywacja przy zachowaniu rezerwacji. | Koszt nieudanej próby jest założeniem; brak dowolnych Q, pełnej naprawy planu i kalibracji produkcyjnej. |
| W4 / U2–U3 | Częściowe i pełne Q, brak narastania długu, stary D po spóźnieniu; niezakłócona praca celu 2 w badanych przebiegach. | Nie dowód nieskończonej żywotności wspólnego modelu ani skuteczności działań. |
| W5 / U4–U7 | Początek blokady zachowany, B tworzy przyczynę w tej samej sprawie, oczekiwanie/przypomnienie nie zamyka jej, zawieszenie i porzucenie są jawne. | Nie wykonano pełnego wariantu odnawiania ograniczonej blokady. |
| W6 / U3–U5 | Praca oddzielona od postępu, E wymusza przyczynę strategii, kontynuacja wymaga podstawy/warunku końca/terminu próby, nowa ocena może otworzyć nową sprawę. | Symboliczne dowody, E=4 w scenariuszu strategii; brak weryfikacji świata zewnętrznego. |
| W7 / U4–U7 | Jedna sprawa, niezmienne terminy przyczyn, pełna odpowiedź, naruszenia bez automatycznego zamknięcia, dowolny wybór sprawy i niezmienność zobowiązań przy przypomnieniu. | Występują jawne naruszenia człowieka/pojemności. Brak gwarancji, że każda decyzja zostanie rozstrzygnięta. |
| W8 / U3,U5 | Dowód musi wskazywać bieżącą wersję; niewłaściwa wersja odrzucona, sukces nie oznacza wykonania anulowanych przydziałów. | v0.6 nie wykonuje zmiany zakresu i pełnego raportowania wielu wersji. Historyczny scenariusz v0.5 nie jest dowodem nowej integracji zmian zakresu. |

## 6. Ograniczenia i bramka do produktu

Wykonano własny model w Pythonie, bez niezależnego model checkera. TLC nie uruchomiono w tej iteracji. Nie twierdzimy, że testy mutacyjne niezależnie certyfikują eksplorator. Nie ma dowodu dla produkcyjnych 336 slotów, dowolnych parametrów i dowolnych przeplotów zdarzeń.

Jawne założenia techniczne oraz niepełne fragmenty są w tabeli v0.6. W szczególności pozostają: pełne wznowienie i zmiana zakresu, odnowienie oczekiwania, rzeczywiste koszty obsługi/przerwania, odpowiedzi globalne i bardziej ogólne planowanie, korekty i trwały zapis. Wybranie późniejszej sprawy jest dozwolone, ale może pogorszyć wykonalność terminów innych spraw; kontrola kolejki rejestruje taki niedobór, nie zabrania samego wyboru.

**Zakończono zaplanowaną iterację dostosowania i ograniczonego sprawdzenia U1–U7. Bramka do implementacji produktu nadal nie jest spełniona.**

**Jeden następny krok:** domknąć i sprawdzić cykl zawieszenie → przegląd → wznowienie z zachowaniem starej historii i nową kontrolą pojemności. v0.6 potrafi zawiesić cel i przyjąć nowy; brakuje zweryfikowanego powrotu tego samego celu. To najbliższy brak w codziennym użyciu zaakceptowanych zasad.
