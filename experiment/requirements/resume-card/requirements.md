# Karta wznowienia — pierwszy przykład wymagań i powiązań

Wersja: 0.1, 2026-09-15. Status: **draft — kompletny materiał do przeglądu**, nie zatwierdzona implementacja. Zlecono przygotowanie przykładu. Nie wykonano jeszcze programu karty ani badań użytkowych.

## Źródło i cel

Źródło: [potrzeby użytkownika](../../gtd-potrzeby-uzytkownika-adhd-v1.md), N05 (odbudowa kontekstu), pomocniczo N02 (rozpoczęcie), hipoteza H03 (karta wznowienia). Identyfikatory N05/H03 odnoszą się wyłącznie do tego dokumentu, nie do własności N1–N8 niezależnej weryfikacji kolejki.

Oczekiwany efekt: użytkownik rozumie, po co wykonywał działanie, na czym skończył i od czego może wrócić do pracy, bez samodzielnego przeszukiwania historii. Jest to hipoteza użyteczności sprawdzana przez UX-RESUME-001, nie automatyczny skutek przejścia testów programu.

Zakres przykładu: odczyt zapisanych danych jednego działania. „Wznowienie” oznacza odzyskanie kontekstu, **nie zmianę statusu zawieszonego celu na aktywny**. Karta nie generuje planu, nie zapisuje pracy, nie wykonuje operacji modelu v0.10 i nie wymaga wyczyszczenia inboxu.

## Słownik i decyzje przyjęte na potrzeby przykładu

- **Bieżący kontekst:** nazwa działania, nazwa powiązanego projektu, nazwa i numer wersji jego celu oraz zapisany powód, jak projekt wspiera cel (`goal_contribution`). Sama nazwa celu nie zastępuje uzasadnienia.
- **Notatka o stanie pracy:** niezmienny wpis z identyfikatorem, datą zapisu UTC, tekstem, identyfikatorem projektu, celu i wersją kryterium w chwili zapisu. Przykład zakłada dopisywanie notatek, bez edycji/korekt wpisów.
- **Ostatnia notatka:** maksimum po parze `(recorded_at, id)`; `id` to unikalna liczba całkowita, data to chwila UTC. Kolejność elementów w pliku nie ma znaczenia. Remis dat rozstrzyga większe `id`.
- **Następny krok:** odrębny zapis `next_step` z tekstem i identyfikatorami kontekstu, którego dotyczy; nie jest automatycznie wnioskowany z notatki.
- **Nieaktualny kontekst:** zapis notatki lub następnego kroku ma inny projekt, cel albo wersję celu niż aktualne powiązanie działania. Sam wiek notatki nie przesądza o nieaktualności.
- **Brak tekstu:** `null`, pusty tekst lub same białe znaki. **Brak powiązania:** `null` albo identyfikator bez odpowiadającego rekordu.
- Daty w tym przykładzie są prezentowane w ISO 8601 UTC. Lokalizacja dat, korekty, równoczesna zmiana danych w trakcie odczytu i trwałość aplikacji pozostają poza tą próbką.
- Zmiana fixture do wariantu zawieszonego ustawia G1 na `paused` i odwołuje otwarty J1 (`cancelled`), zachowując jego D, historyczne naruszenie i sprawę C1. Nie tworzymy aktywnego zobowiązania pracy dla zawieszonego celu.
- Karta jest dostępna również dla celu zawieszonego. Dane są odczytywane z jednego spójnego obrazu stanu. Dostęp do karty nie zależy od liczby elementów inboxu.

Te decyzje usuwają niejednoznaczności przykładu. Nie ustanawiają ogólnej architektury produktu. Brak lub nieaktualność danych ma być widoczna; nie zamieniamy ich automatycznie w obowiązek wypełnienia formularza.

## Rejestr wymagań

Każdy identyfikator poniżej ma rewizję **1** i status **draft**. „System musi” opisuje proponowany kontrakt funkcji po jego przyjęciu. Kryteria AC są przypisane do konkretnego wymagania; testy wskazane w macierzy opisują dowody, które dopiero należy wykonać.

### REQ-RESUME-001 — pokaż sens działania

Źródło: N05 → H03. Gdy użytkownik otworzy kartę istniejącego działania z prawidłowymi powiązaniami, system musi pokazać nazwę działania, nazwę projektu, nazwę i wersję celu oraz zapisane `goal_contribution` w jednym widoku, bez konieczności otwierania innego rekordu.

- AC1: wartości odpowiadają aktualnym powiązaniom, nie kontekstowi historycznej notatki.
- AC2: odczytanie wszystkich pięciu informacji nie wymaga przejścia do innego rekordu. Dopuszczalne jest przewijanie; nie narzucamy rozdzielczości ekranu.

### REQ-RESUME-002 — wybierz ostatnią notatkę

Źródło: N05 → H03. Gdy istnieje co najmniej jedna notatka o stanie pracy danego działania, system musi pokazać tekst i datę ostatniej notatki według zdefiniowanej reguły wyboru.

- AC1: wybór jest niezależny od kolejności notatek na wejściu.
- AC2: przy tej samej dacie wygrywa większe `id`.
- AC3: tekst i data pochodzą z tego samego wpisu; notatki innych działań nie uczestniczą w wyborze.

### REQ-RESUME-003 — nazwij brak informacji

Źródło: N02/N05 → H03. Jeśli brakuje notatki, powiązania z projektem lub celem, uzasadnienia, następnego kroku albo materiałów, system musi wskazać brak danej informacji przy odpowiadającej jej części karty, zachowując dostęp do informacji istniejących.

- AC1: komunikat rozróżnia brak notatki, projektu, celu, uzasadnienia, kroku i materiałów; nie pokazuje fikcyjnej treści ani technicznego `null`.
- AC2: brak jednej części nie powoduje ukrycia pozostałych części ani żądania uzupełnienia przed wyświetleniem.
- AC3: nieistniejące działanie daje komunikat „nie znaleziono działania”, bez treści karty innego działania.

### REQ-RESUME-004 — odczyt nie zmienia zobowiązań

Źródło: H03, U1/U2/U3/U7, W1/W8. Gdy karta jest otwierana, ponownie otwierana lub zamykana, system musi zachować bez zmian stan domenowy: cele i ich statusy, powiązania, wersje kryteriów, przydziały i terminy, wykonanie, plan, sprawy, inbox, notatki, kroki, materiały, historię i naruszenia.

- AC1: porównanie stanu domenowego przed i po operacji daje równość.
- AC2: dotyczy także niekompletnych danych, celu zawieszonego i zaległości.
- AC3: możliwa telemetria techniczna poza stanem domenowym nie jest wykonaniem pracy ani rozstrzygnięciem sprawy. W tej próbce nie definiujemy telemetrii.

### REQ-RESUME-005 — pokaż zapisany krok i materiały

Źródło: N02/N05 → H03. Jeśli zapisano następny krok lub materiały działania, system musi pokazać tekst kroku oraz etykiety i adresy zapisanych materiałów na karcie.

- AC1: treść pochodzi z danych danego działania; wyświetlenie nie otwiera materiałów automatycznie.
- AC2: brak materiałów nie blokuje kroku i odwrotnie.
- AC3: obecność kroku nie jest potwierdzeniem jego wykonalności. Przy nieaktualnym kontekście obowiązuje REQ-RESUME-006.

### REQ-RESUME-006 — odróżnij dawny kontekst

Źródło: N05 → H03, W8. Jeśli kontekst ostatniej notatki lub następnego kroku różni się od aktualnego albo nie można ustalić aktualnego powiązania, system musi oznaczyć odpowiedni zapis jako wymagający sprawdzenia aktualności i pokazać zapisane identyfikatory projektu, celu oraz wersję.

- AC1: ocena dotyczy osobno notatki i kroku; aktualna notatka nie uwiarygadnia starego kroku.
- AC2: historyczna notatka pozostaje widoczna z datą; nie jest przepisywana na nową wersję.
- AC3: komunikat nie twierdzi, że dawny krok jest aktualną rekomendacją lub że osiągnięto nową wersję celu.

### REQ-RESUME-007 — dostęp bez porządkowania kolejki

Źródło: N01/N02/N05 → H03, U7. Gdy użytkownik wybierze istniejące działanie, system musi umożliwić otwarcie jego karty bez wymogu przetworzenia inboxu, zamknięcia otwartych spraw lub aktywacji celu.

- AC1: otwarte sprawy, zaległe przydziały i niepusty inbox nie blokują odczytu.
- AC2: karta celu zawieszonego pokazuje jego rzeczywisty status; otwarcie nie wznawia zobowiązania.
- AC3: zezwolenie na odczyt nie jest zezwoleniem na pracę, aktywację lub pominięcie zależności wymagających decyzji.

## Macierz powiązań — stan na 2026-09-15

Wszystkie TC mają status **specified / not_run**, implementacja ma status **not_implemented**, brak wyników wykonania. „TC” oznacza przypadek sprawdzający zachowanie programu; „UX” oznacza badanie z użytkownikiem. Jeden wiersz z kilkoma TC nie oznacza, że samo ich istnienie dowodzi pełnego pokrycia.

| Źródło | Wymaganie / rewizja | Kryteria → scenariusze w pliku feature | Planowany poziom dowodu |
| --- | --- | --- | --- |
| N05/H03 | REQ-RESUME-001 / 1 | AC1–2 → TC-RESUME-001; AC1 → TC-RESUME-008 | Integracja danych + test widoku. |
| N05/H03 | REQ-RESUME-002 / 1 | AC1,3 → TC-RESUME-002; AC2–3 → TC-RESUME-003 | Test selekcji danych + test widoku daty/tekstu. |
| N02/N05/H03 | REQ-RESUME-003 / 1 | AC1–2 → TC-RESUME-004, TC-RESUME-005; AC3 → TC-RESUME-006 | Parametryzowane testy danych i widoku. |
| U1/U2/U3/U7/W1/W8/H03 | REQ-RESUME-004 / 1 | AC1–3 → TC-RESUME-007 | Integracja: pełny obraz stanu przed/po, także przy ponowieniu. |
| N02/N05/H03 | REQ-RESUME-005 / 1 | AC1 → TC-RESUME-001; AC2 → TC-RESUME-004; AC3 → TC-RESUME-009 | Integracja danych + test widoku i braku automatycznego otwierania zasobów. |
| N05/H03/W8 | REQ-RESUME-006 / 1 | AC1–3 → TC-RESUME-008, TC-RESUME-009, TC-RESUME-010 | Testy zmiany wersji/powiązania i brakującego kontekstu. |
| N01/N02/N05/H03/U7 | REQ-RESUME-007 / 1 | AC1–3 → TC-RESUME-011 | Test ścieżki wejścia w widoku + kontrola stanu. |
| N02/N05/H03 | UX-RESUME-001, protokół 0.1 | [Plan badania](validation.md) | Obserwacja użytkownika — nie zastępuje TC. |

Specyfikacja scenariuszy: [resume-card.feature](resume-card.feature). Dane syntetyczne: [fixtures.json](fixtures.json). Raport na dziś: **7 wymagań opisanych, 11 definicji scenariuszy, 0 wykonanych testów produktu, 0 badań użytkowych**. Scenariusze parametryzowane reprezentują więcej niż jeden przypadek wejściowy; nie liczymy ich jako wykonanych testów.

## Jak czytać i rozwijać ten przykład

Łańcuch: potrzeba w dokumencie źródłowym → H03 → REQ z rewizją → AC → TC → przyszły wynik dla rewizji wymagania i commita implementacji. UX-RESUME-001 wiąże się bezpośrednio z N02/N05/H03. Wyniki modeli v0.6–v0.10 nie są dowodem realizacji karty.

Nie wybrano jeszcze formatu całego rejestru, frameworka BDD ani generatora raportu. Tag w `.feature` jest tu propozycją identyfikacji. Plik nie ma implementacji kroków i nie jest uruchomionym testem. Kod i scenariusze zapisano po angielsku, objaśnienia po polsku.

Przy późniejszym wyborze traceability potrzebne będą: stabilne ID, kwalifikowane odnośniki do źródeł, rewizja wymagań, oddzielne statusy akceptacji/implementacji/weryfikacji/walidacji oraz odnośniki do wyników z wersją programu. Nie wystarczy status „pokryte”, gdy test jest tylko zaplanowany, pominięty, nieaktualny lub sprawdza część AC.

Przed implementacją produktu przejrzeć semantykę karty, koszt utrzymywania danych i wynik próby UX. Propozycje należy poprawiać z zachowaniem ID oraz zwiększeniem rewizji przy zmianie znaczenia. Otwarte decyzje: docelowy sposób wejścia do karty, lokalizacja dat, utrzymywanie/korygowanie kontekstu, zachowanie przy równoczesnych zmianach. Nie blokują opisania tej próbki, ale nie wolno uznać ich za rozwiązane przez testy odczytu statycznych danych.
