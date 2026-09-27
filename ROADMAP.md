# GTD — roadmapa i bramka do produktu

Aktualizacja: 2026-09-15, po pierwszym przykładzie wymagań karty wznowienia. Źródło zaakceptowanych reguł: [U1–U7](gtd-ustalenia-v1-2026-09-15.md). Aktualny model: [v0.10](README-v0-10.md).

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
| Pierwszy przykład wymagań i traceability | [Karta wznowienia](requirements/resume-card/requirements.md): 7 wymagań draft, 11 definicji scenariuszy, dane i protokół UX. Brak implementacji i wykonanych testów produktu; format raportu do oceny. |
| Odtwarzalność | Dostępne źródła, wyniki, ślady błędów i instrukcje. Starsze wersje zachowane. |

## Roadmapa realizacji — małe fragmenty od potrzeby do dowodu

Plan zapisany na polecenie użytkownika z 2026-09-15. Pierwszym fragmentem jest karta wznowienia N05/H03. Nie trzeba opisywać całego produktu ani budować rozbudowanego raportowania przed sprawdzeniem tego fragmentu.

| Etap | Praca i rezultat | Warunek zakończenia | Stan |
| --- | --- | --- | --- |
| R1. Przegląd pierwszego przykładu | Ocena 7 wymagań, przypadków granicznych i kosztu utrzymywania danych; minimalna karta do próby. [Przegląd](requirements/resume-card/review.md). | Jednoznaczny minimalny wariant po przeglądzie z użytkownikiem; rozbieżności zapisane i wymagania zaktualizowane, jeśli potrzebne. | Rozpoczęty. Analiza dokumentów wykonana; przegląd na rzeczywistej notatce oczekuje na materiał użytkownika. |
| R2. Próba na prostym prototypie | Jedna rzeczywista sprawa po przerwie, obserwacja odzyskania sensu, stanu i pierwszego kroku według UX-RESUME-001. | Zapisane obserwacje i decyzja: zachować, uprościć lub zmienić wariant. Przegląd ekspercki nie zastępuje tej próby. | Plan gotowy; not_run. |
| R3. Wybór formatu wymagań i traceability | Porównanie kilku podejść na tej samej karcie: powiązania, rewizje, czytelność, raport. Próba zmiany wymagania i wskazania dowodów wymagających ponownego sprawdzenia. | Wybrany format i mały przykładowy raport pokazujący także brak testów. | Do wykonania po R1–R2; można wcześniej zebrać kandydatów, bez budowania docelowego narzędzia. |
| R4. Pierwsza implementacja karty | Odczyt kontekstu, braki, dawna wersja, ochrona stanu; automatyzacja odpowiednich scenariuszy. | Działający fragment i wyniki testów powiązane z rewizjami wymagań oraz wersją kodu. | Nierozpoczęty. Pierwszy odczyt/prototyp nie jest pełnym rdzeniem GTD. |
| R5. Pierwszy automatyczny raport | Połączenie rejestru z rzeczywistymi wynikami; próby błędnych i brakujących powiązań. | Raport rozróżnia test opisany, wykonany, nieudany, pominięty i nieaktualny; nie utożsamia powiązania z pełnym pokryciem. | Nierozpoczęty. |
| R6. Krótki pilotaż karty | Rzeczywiste powroty do pracy i pomiar wysiłku zapisywania kontekstu. | Ocena korzyści wobec kosztu utrzymania; zapis ograniczeń i decyzja o dalszym rozwoju. | Nierozpoczęty; wymaga realnych powrotów użytkownika. |
| R7. Kolejne fragmenty produktu | Opracowanie jednej notatki, powrót po przerwie, widoczność domknięcia projektu. Dla każdego powtórzenie drogi potrzeba → wymagania → implementacja → testy → próba użytkowa. | Każdy wybrany fragment ma uzasadnienie, sprawdzone zachowanie i wynik walidacji. | Kolejność do oceny po pierwszym pilotażu; nie jest obietnicą wdrożenia wszystkich hipotez. |

## Osobny tor poprawności i pozostałe zobowiązania projektu

Nowy porządek pracy nie usuwa wcześniejszych luk. Badania użytkowe można prowadzić bez czekania na pełny model checker. Fragment odczytu można sprawdzać bez implementowania wszystkich operacji zmiany zobowiązań.

| Obszar | Pozostała praca / bramka |
| --- | --- |
| Polityka administracji | Wybór P1–P3 i granic zmian Q/planu; ocena kosztu poznawczego obok liczby ADMIN. Przegląd polityki jest wykonany, wybory nadal otwarte. |
| Niezależna weryfikacja | [Odrębny model kolejki N1–N8](gtd-plan-niezaleznej-weryfikacji-v1.md), narzędzie, logi i kontrprzykłady. Nie jest dowodem użyteczności karty. |
| Parametry i W1–W8 | Parametry docelowe, pozostałe własności i granice gwarancji; brak dowodu dla 336 slotów. Wykonane v0.9/v0.10 pozostają modelami ograniczonymi. |
| Rdzeń operacji produktu | Dane, walidacja i integracja zaakceptowanych operacji. Przed implementacją operacji zmieniającej zobowiązania należy rozstrzygnąć właściwą politykę i wymagania; samo R4 nie zamyka tej bramki. |
| Trwały zapis i korekty | Projekt audytu faktów, transakcji, ponowień, restartu, czasu i kalendarza przed implementacją zapisu. Pilot z pamięcią ulotną wymaga jawnego ograniczenia; nie udajemy trwałego produktu. |
| Pełny interfejs i pilotaż GTD | Po zebraniu fragmentów sprawdzić cały codzienny proces. Sukces pilotażu karty nie oznacza gotowości całej v1. |

Integracje i wykonywanie działań przez agentów pozostają poza zatwierdzoną v1. Nie wyznaczono dat zakończenia całej aplikacji; oszacowanie kolejnego fragmentu oprzemy na koszcie pierwszej implementacji.

## Zasady planowania i raportowania

Roadmapa opisuje potrzeby, fragmenty, zależności i warunki zakończenia. [Plan bieżącej karty](requirements/resume-card/review.md) opisuje konkretne zadania i brakujące dowody. Nie podajemy procentu ukończenia całego projektu.

Pierwszy raport traceability ma odpowiedzieć: skąd pochodzi wymaganie, czy jest przyjęte, jakie AC/testy je sprawdzają, co wykonano dla jakiej wersji oraz czy mamy obserwację przydatności. Status akceptacji, implementacji, weryfikacji i walidacji jest oddzielny.

**Bieżące zadanie: R1 — przegląd minimalnej karty na konkretnym przypadku.** Analiza dokumentów i syntetyczny przykład są zapisane; odpowiedź użytkownika jest potrzebna do części dotyczącej jego rzeczywistej pracy. Nie jest potrzebna ponowna zgoda na sam przegląd. Potem R2 — próba, R3 — wybór formatu; raportowanie ma obsłużyć pierwszy fragment, nie stać się osobnym rozbudowanym produktem.
