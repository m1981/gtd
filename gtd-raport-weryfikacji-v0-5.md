# GTD — raport weryfikacji v0.5

Data: 2026-09-14. Wykonano wspólny model w Pythonie. Zakres produktu jest zatwierdzony, D1–D5 i nowe warianty polityki pozostają robocze. Bramka do implementacji produktu **nie jest zamknięta**.

## 1. Odtworzenie bazy

Uruchomiono `python3 check_model.py --output results-reproduced.json`. Porównanie całych struktur JSON, wraz ze śladami mutacji, jest identyczne. Zachowano `results.json` i oryginalny kod.

Potwierdzono 3201 stanów, 96496 przejść z rozróżnieniem wejść i 38368 krawędzi w trzech osobnych grafach planera, 100 scenariuszy i 6 mutacji. SHA-256 bazowego pliku: `825e2fe4f43359fe54eb51b8757e44869d8decbd030bd22f7758a325140e5ccb`.

## 2. Nowy wynik i dokładne granice

| Sprawdzenie | Wynik | Co rzeczywiście wyliczono |
| --- | --- | --- |
| Wspólne scenariusze | 50 przeszło | 10 przypadków × 5 faz początkowych. Projekty, odblokowanie z zaległością, zawieszenie, koszt 2, brak odpowiedzi, EDF, utrata pojemności, strategia, zakres/sukces i obsługa administracyjna. |
| Prefiksy zdarzeń | 1535 przebiegów, 20225 wykonanych kroków | Wszystkie dopuszczone prefiksy długości 3 dla każdej z 5 faz, każdy z 12 dalszymi krokami bez nowych zdarzeń i bez zgody człowieka. Liczba kroków obejmuje wspólnie wykonane prefiksy, nie jest liczbą unikalnych krawędzi grafu. |
| Planer we wspólnym stanie | 183 kroki gotowych celów | Q = (1,1,1) i (2,1,1), wszystkie 5/6 faz, po 3 cykle. W każdym odwiedzonym stanie zbadano wszystkie wzorce planu: 371 dopuszczeń i 1375 odmów. Do kontynuacji wybierano deterministycznie jeden dopuszczony wzorzec. |
| Odstępstwo wykonawcy | 11 przebiegów | Cały cykl bez pracy, potem 2 cykle realizacji planu. Wszystkie trzy pierwotne przydziały mają naruszenia i zostają późno wykonane bez zmiany D. |
| Granice | Osiągnięte | Częściowe Q, pełne Q dokładnie w D oraz opłacona odpowiedź dokładnie w R bez naruszenia tej decyzji. |
| Mutacje nowego modelu | 7 wykrytych | Te same przejścia i asercje, z celowo zmienioną regułą; ślady i wejścia reprodukcji w JSON. |

Prefiksy obejmują `none`, koniec projektu, blokadę, odblokowanie, przypomnienie, utratę pojemności celu i administracji. Zdarzenia dotyczą celów 0/1; utrata czasu pracy dotyczy celu 0. Cel 2 pozostaje gotowy i ma dostępną rezerwację. Brak jego naruszeń wynika z wykonanych przejść; nie jest założony jako przesłanka.

Nie wyliczono wszystkich sekwencji decyzji człowieka, postępu ani zmian planu w grafie wspólnym. Nie wykonano analizy cykli wspólnego modelu. Dowód braku cyklu pomijającego Q pozostaje wyłącznie wynikiem starego, wydzielonego planera. Nowe sprawdzenia potwierdzają ochronę niedotkniętego celu w badanych skończonych przebiegach, nie bezwarunkowy brak zagłodzenia.

## 3. Najważniejsze zachowania i problemy ujawnione przez próbę

### Ostatni projekt nie kończy celu

`last_project`, faza 0: koniec jedynego projektu usuwa gotowe działanie i otwiera UZUPEŁNIENIE. Nie powstaje dowód sukcesu. Powrót do pracy wymaga opłaconego ustalenia działania. Odpowiedź przed D jest odrzucana, jeśli przed D nie ma już wystarczających rezerwacji. Wariant `recover_late` może potem jawnie dopuścić realizację spóźnionego przydziału; naruszenie pozostaje.

To ważna konsekwencja: samo zachowanie tygodniowej rezerwacji nie gwarantuje terminu przydziału, gdy cel spędził swój slot w UZUPEŁNIENIU. Nie ukryto tego przez przesunięcie D.

### Odblokowanie i zaległość

`unblock_backlog`, faza 0: blokada rozpoczyna się w t=0, decyzja o B powstaje w t=3, D przydziału mija w t=5. Odblokowanie w t=8 daje UZUPEŁNIENIE. Opłacona jawna zgoda na późne wykonanie pojawia się w t=14, stary przydział zostaje wykonany w t=16, nadal z D=5 i naruszeniem w historii. Kolejny przydział powstaje dopiero po pełnym Q.

Model celowo nie nalicza dodatkowego Q za każdy miniony cykl. To interpretacja D2 do potwierdzenia, a nie dowód, że taki rodzaj zaległości odpowiada oczekiwaniom użytkownika.

### Koszt i przeciążenie kolejki

`queue_cost`, faza 0: decyzja po B powstaje w t=3, wymaga 2 jednostek i ma termin 9. Początkowo możliwe są dwa sloty ADMIN kończące się w 4 i 9. Człowiek nie odpowiada w pierwszym; w t=4 zostaje wykryty niedobór. Sama sprawa niedoboru również kosztuje czas. Zaległy przydział dokłada w t=5 kolejną decyzję. Pierwsza odpowiedź zostaje ukończona dopiero w t=14, z zachowaniem naruszenia R=9.

Wcześniejsze terminy pozostają niezmienne. Koszt i konflikt są jawne, a cele niedotknięte blokadą dalej pracują. W innych prefiksach jednoczesne sprawy dla dwóch celów konkurują o tę samą administrację.

Ścisłe EDF ujawnia też blokowanie późniejszych decyzji: jeśli najstarsza wymaga `restore`, a człowiek dostarcza wyłącznie `renew_block`, sprawa pozostaje na początku kolejki. Ukończony minimalny koszt nie jest decyzją. Model rejestruje kolejne próby i przekroczenia, lecz nie potrafi wymusić właściwej odpowiedzi. Nie uznajemy tego za spełnienie terminowej obsługi W7.

### Powiązane sprawy

Odpowiedź dla blokady może ustanowić dalsze działanie, a osobna sprawa uzupełnienia pozostaje otwarta. Zawieszenie również nie usuwa innych otwartych spraw. To widoczny koszt zachowawczej reguły „zamykaj tylko obsługiwaną sprawę”. Przed produktem trzeba zdefiniować, kiedy jedna decyzja rozstrzyga kilka przyczyn, z zachowaniem osobnych terminów i historii.

## 4. Mutacje i kontrprzykłady

| Mutacja | Wykrycie | Długość śladu |
| --- | --- | ---: |
| Koniec projektu automatycznie oznacza sukces | `active_goal_accounted`: pozostaje otwarta obietnica celu oznaczonego jako zakończony. Niezależnie bazowy inwariant wymaga wersjonowanego dowodu sukcesu. | 1 |
| Odblokowanie pomija UZUPEŁNIENIE | `unblock_requires_update` | 9 |
| Odblokowanie odnawia D | `immutable_job_identity` | 9 |
| Zawieszenie usuwa naruszenia | `append_only_breaches` | 9 |
| Administracja poza ADMIN | `administration_has_cost` | 1 |
| Obsługa od końca EDF | `earliest_deadline_first` | 9 |
| Upływ R automatycznie zamyka decyzję | `decision_requires_paid_answer` | 9 |

`results-v0-5.json → mutations` zawiera nazwę scenariusza, fazę, naruszoną asercję, kolejne wejścia, wykonawcę slotu, obsługiwaną decyzję oraz końcową księgę. Mutacje sprawdzają czułość wybranych asercji; nie są niezależną certyfikacją eksploratora.

## 5. Mapowanie W1–W8

| Własność | Wykonane sprawdzenie | Pokrycie i pozostała luka |
| --- | --- | --- |
| W1 | Dopisywanie historii i naruszeń, niezmienne D/tożsamość, niezmienne zamknięte rekordy, zachowanie wersji; zawieszenie i zmiana zakresu. | Częściowe. Brak przeglądów, wznowienia, korekt, restartu i trwałego zapisu. |
| W2 | Ostatni projekt i odblokowanie rzeczywiście tworzą UZUPEŁNIENIE ze sprawą i R; GOTOWY ma konkretne działanie, wymagana jest opłacona kontynuacja. | Częściowe. Jedna symboliczna struktura projektu; brak pełnego modelu przerwanego zapisu i semantyki łączenia spraw. |
| W3 | Chronione rezerwacje, ograniczenie slotów ADMIN, koszt 1/2, EDF i wykrywanie niedoboru, odrzucane przeplanowania. | Częściowe. Nowa aktywacja nie jest przejściem wspólnego modelu. Pełne planowanie zaległych celów i parametry produkcyjne otwarte. |
| W4 | Jedna jednostka zasila jeden przydział, częściowe Q nie odnawia D, wykonanie dokładnie w D, rejestracja spóźnienia, brak naruszeń celu 2 w zakłóceniach. | Ograniczone przebiegi. Brak dowodu żywotności całego procesu; przy braku wykonania oczekiwanym wynikiem jest naruszenie. |
| W5 | B tworzy decyzję; przypomnienia nie zmieniają początku; odnowiona próba ma podstawę i ograniczenie, historia blokady zostaje. | Częściowe. Symboliczny warunek wyjścia, brak zewnętrznej walidacji i dowolnych sekwencji odnowień w grafie. |
| W6 | Praca nie zapisuje postępu, E otwiera strategię, nowa próba ma podstawę i warunek zakończenia, data braku efektu nie jest zerowana. | Częściowe scenariusze dla E=4; nie dowód skuteczności strategii ani prawdziwości dowodów. |
| W7 | Terminy i koszt decyzji, EDF, jawna odpowiedź, konflikt administracji, naruszenie bez automatycznego zamknięcia. | Wykrywanie i historia są sprawdzone. Terminowa realizacja zależy od pojemności i człowieka; obecne przebiegi zawierają jawne naruszenia W7. |
| W8 | Zmiana wersji anuluje stary przydział, nie oznacza go jako wykonanego; sukces ma dowód właściwej wersji. | Ograniczony scenariusz dwóch wersji. Brak rzeczywistych kryteriów, walidacji dowodów i raportowania sukcesów w produkcie. |

## 6. TLC i odtwarzalność

W tej sesji wykonano `java -version`: system zgłosił „Unable to locate a Java Runtime”. Sprawdzono typowe lokalne katalogi Javy; nie znaleziono gotowego środowiska do uruchomienia TLC. Nie instalowano Javy ani nie uruchamiano TLC. Nie ma nowego niezależnego wyniku TLA+; ograniczeniem jest także brak oddzielnej formalnej specyfikacji wspólnego modelu. Nie wnioskujemy, że instalacja jest niemożliwa.

Instrukcje uruchomienia i reprodukcji: `README-v0-5.md`. Wszystkie sprawdzenia korzystają z biblioteki standardowej i kończą się błędem przy niespełnionej asercji lub niewykrytej mutacji. Należy uruchamiać bez `python -O`.

## 7. Bramka do produktu i jeden następny krok

**Bramka pozostaje otwarta.** Są wykonywalne dowody dla opisanych fragmentów, ale nie podstawy do deklaracji poprawności całego procesu.

Blokery: polityka zaległości i jawnego późnego wykonania; łączenie spraw i obsługa najstarszej nierozstrzygniętej decyzji; rzeczywisty budżet administracji; połączenie aktywacji/wznowienia z konfliktami; niezależne sprawdzenie oraz zakres parametrów obejmujący docelowe T/Q. Korekty i trwały zapis wymagają później odrębnej specyfikacji.

**Następny krok:** przygotować i rozstrzygnąć jedną kartę polityki zaległości oraz powiązanych decyzji, wykorzystując kontrprzykłady `unblock_backlog` i `queue_cost`. Ta decyzja określi, jaki model warto następnie sprawdzać niezależnie i rozszerzać na parametry produkcyjne.
