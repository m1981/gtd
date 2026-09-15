# GTD — roadmapa i bramka do produktu

Aktualizacja: 2026-09-15, po zapisie potrzeb użytkownika w kontekście ADHD. Źródło zaakceptowanych reguł: [U1–U7](gtd-ustalenia-v1-2026-09-15.md). Aktualny model: [v0.10](README-v0-10.md).

## Co już wykonano

| Obszar | Stan i znaczenie |
| --- | --- |
| Zakres jednoosobowego produktu v1 | Zatwierdzony. |
| Wymagania W1–W8 | Zapisane; nie oznacza to pełnej weryfikacji wszystkich własności. |
| Zaległość, wykonanie, jedna sprawa celu i swobodny wybór kolejki | U1–U7 zatwierdzone; model v0.6 wykonany i sprawdzony w ograniczonym zakresie. |
| Zawieszenie, przegląd, wznowienie tej samej tożsamości | Wykonane i sprawdzone w ograniczonym zakresie w v0.7. |
| Zmiana zakresu, wersjonowanie i raport sukcesów | Wykonany wariant modelu v0.8, także przy zaległości i zawieszeniu. Protokół płatnej edycji przed odpowiedzią jest jawnym założeniem próby. |
| Ograniczone odnowienie blokady | Wykonane w v0.9: podstawa, reakcja, warunki wyjścia/końca i współdziałanie z E, z zachowaniem historii. Sprawdzenia ograniczone do opisanych konfiguracji. |
| Powiązana naprawa pojemności i sprawy celu | Wykonana w v0.10: dwie płatności ADMIN, atomowe zamknięcie obu spraw, unieważnianie nieaktualnej propozycji. Protokół i koszt przerwania są założeniami próby. |
| Polityka kosztów i granice operacji | [Przegląd wykonany](gtd-polityka-administracji-v1.md); rekomendacje P1–P3 czekają na wybór. Ujawniono niejednoznaczność między rozliczaniem pakietu v0.10 a U6. |
| Potrzeby użytkownika i koszt poznawczy | [Wstępne rozpoznanie zaakceptowane](gtd-potrzeby-uzytkownika-adhd-v1.md): unikanie, trudność rozpoczęcia, nadmiar decyzji, utrata kontekstu i brak widocznego domknięcia. Funkcje pozostają hipotezami do sprawdzenia. |
| Odtwarzalność | Dostępne źródła, wyniki, ślady błędów i instrukcje. Starsze wersje zachowane. |

## Co jeszcze przed nami

| Etap | Konkretna pozostała praca | Warunek zakończenia |
| --- | --- | --- |
| Badanie procesu przed rdzeniem | Powrót po gorszym tygodniu i opracowanie jednej notatki na prostym prototypie; następnie krótka próba codzienna. Możliwe obok weryfikacji technicznej. | Obserwacje wysiłku, liczby decyzji, odzyskania kontekstu i zachowania ważnych zobowiązań; decyzja, które mechanizmy zachować lub uprościć. Badania jeszcze nie wykonano. |
| 1. Semantyka blokad — wykonany model v0.9 | Ograniczone odnowienie i jego sprawdzenia są wykonane. Parametry i prognozowanie przyszłych reakcji nadal wymagają oceny w etapach 2–3. | Osiągnięto wykonywalne przejścia i ograniczone sprawdzenia W5/W6 bez zerowania historii; nie jest to pełny dowód procesu. |
| 2. Domknięcie polityki administracji i konfliktów | Wykonane modele i tabela polityki. Pozostaje wybór P1–P3 oraz granic Q/planu; propozycja pierwszego rdzenia jest zapisana, ale niezatwierdzona. | Rozdzielenie i ograniczone testy wykonane. Zakończenie wymaga jeszcze jawnego wyboru polityki oraz sprawdzenia zmian wynikających z wyboru. |
| 3. Weryfikacja przed rdzeniem produktu | [Plan pierwszego niezależnego sprawdzenia gotowy](gtd-plan-niezaleznej-weryfikacji-v1.md): pojedyncze sprawy i kolejka. Pozostają wykonanie odrębnym narzędziem, parametry docelowe i dalsze luki W1–W8. | Jawny raport, co jest gwarantowane, pod jakimi założeniami i co pozostaje ryzykiem. Sam wzrost liczby scenariuszy nie zamyka etapu. |
| 4. Rdzeń aplikacji | Model danych i wykonywalne operacje produktu, walidacja, testy integracyjne. | Działający rdzeń realizujący zaakceptowaną specyfikację. Obecne skrypty weryfikacyjne nie są tym rdzeniem. |
| 5. Trwały zapis i korekty | Zachowanie historii, poprawki faktów z audytem, transakcje, restart/odtwarzanie, czas rzeczywisty i kalendarz. | Sprawdzone zachowanie przy awarii, ponowieniu operacji i korekcie danych. Specyfikację tego etapu należy przygotować przed jego implementacją. |
| 6. Interfejs | Cele, projekty, działania, plan, rejestracja wyników, jedna sprawa na cel, przeglądy i raport wersji. | Użytkownik przechodzi codzienny proces bez znajomości szczegółów modelu. |
| 7. Pilotaż jednej osoby | Użycie w realnym tygodniu pracy, pomiar kosztu obsługi, korekta uciążliwych reguł i zachowania przy zakłóceniach. | Ocena przydatności i decyzja, czy v1 nadaje się do regularnego używania. |

Etapy rdzenia i zapisu będą wymagały wspólnego projektu danych; tabela pokazuje zakres, nie obietnicę ścisłego rozdzielenia prac. Integracje i wykonywanie działań przez agentów pozostają poza zatwierdzoną v1.

## Aktualna bramka

**Nie rozpoczęto implementacji produktu.** Istnieje wspólny model z ograniczonymi wynikami, ale nie pełny dowód procesu. Nie ma wyniku niezależnego model checkera ani dowodu dla produkcyjnych 336 slotów. Nie wszystkie D1–D5 i parametry są zatwierdzone; akceptacja U1–U7 dotyczy ich określonych fragmentów.

Nie podajemy procentu ukończenia: zbudowany model i przyszła aplikacja mają różny zakres, a czas implementacji nie został oszacowany.

**Najbliższy krok techniczny:** wykonać plan niezależnej weryfikacji uzgodnionej semantyki pojedynczych spraw i wyboru kolejki (N1–N8), z odrębnym zapisem przejść i narzędziem. Nie zależy to od wyboru nowych rekomendacji P1–P3. Równolegle do dalszej pracy technicznej pozostaje decyzja produktowa o kosztach i operacjach łączonych; nie uznajemy jej za podjętą przez samo polecenie przygotowania analizy.

**Najbliższy krok badawczy:** sprawdzić powrót po przerwie i przygotowanie jednego wykonalnego działania na rzeczywistej notatce użytkownika, zgodnie z [rozpoznaniem potrzeb](gtd-potrzeby-uzytkownika-adhd-v1.md). Nie odkładać tego do gotowego interfejsu. Wynik ma pomóc ograniczyć koszt procesu; niezależny model checker nadal sprawdza inny aspekt — poprawność reguł.
