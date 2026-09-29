# Obecny model GTD — diagramy do wspólnego przeglądu

Stan: 2026-09-29. Diagramy są widokami na dokumentację, nie wynikiem nowej weryfikacji ani opisem gotowej aplikacji.

**Legenda:** M = mechanizm obecny w ograniczonych modelach Python; S = specyfikacja/szkic produktu bez implementacji; P = propozycja wymagająca doprecyzowania. M nie oznacza zatwierdzenia wszystkich założeń modelu. Połączenie w diagramie nie dowodzi, że integracja została wykonana.

Źródła: [U1–U7](../../gtd-ustalenia-v1-2026-09-15.md), [v0.7](../../gtd-tabela-przejsc-v0-7.md), [v0.8](../../gtd-tabela-przejsc-v0-8.md), [v0.9](../../gtd-tabela-przejsc-v0-9.md), [v0.10](../../gtd-tabela-przejsc-v0-10.md), [karta](../../requirements/resume-card/requirements.md), [architektura danych](../resume-card/README.md).

## 1. Całość procesu i miejsce przeglądów

```mermaid
flowchart TD
    Capture["S: Szybka notatka / inbox"] --> Clarify["P: Doprecyzowanie po jednym pytaniu"]
    Clarify --> Idea["S: Pomysł i zapisany kontekst"]
    Idea --> Admission["M: Jawne przyjęcie zobowiązania i kontrola pojemności"]
    Admission --> Goal["M: Cel z wersją kryterium"]
    Goal --> Project["S: Projekt i następne działanie"]
    Project --> Card["S: Karta wznowienia kontekstu"]
    Card --> Work["M: Praca nad przydziałem Q do D"]
    Work --> Result["M: Wynik próby i historia pracy"]
    Result --> Progress["M: Osobne potwierdzenie postępu lub sukcesu"]
    Result --> Update["S: Krótki zapis miejsca zakończenia"]
    Update --> Card
    Goal --> Triggers["M: Blokada / zaległość / brak postępu / brak działania"]
    Triggers --> Cases["M: Sprawa celu i osobna sprawa pojemności"]
    Cases --> Decisions["M: Jawne rozstrzygnięcie"]
    Decisions --> Goal
    Review["P: Pełny przegląd GTD"] -. obejmuje .-> Capture
    Review -. obejmuje .-> Idea
    Review -. obejmuje .-> Project
    Review -. obejmuje .-> Goal
    Review -. obejmuje .-> Cases
    Review -. pomaga wybrać .-> Card
```

Przejście przez kartę nie jest obowiązkowe przed pracą i nie nadaje uprawnień do pracy przy nierozwiązanej zależności. Strzałki pokazują powiązania, nie automatyczne zmiany stanu. W modelach jest kontrola przyjęcia zobowiązania, ale nie cały interfejs przekształcania inboxu w projekty. Praca, postęp i osiągnięcie pozostają oddzielnymi faktami.

## 2. Stany celu w modelach

```mermaid
stateDiagram-v2
    state "Aktywny cel" as Active {
        state "Gotowy do pracy" as Ready
        state "Wymaga ustalenia dalszego działania" as NeedsUpdate
        state "Zablokowany" as Blocked
        Ready --> NeedsUpdate: potrzeba aktualizacji dalszej ścieżki
        Ready --> Blocked: pojawienie się przeszkody
        NeedsUpdate --> Blocked: pojawienie się przeszkody
        Blocked --> NeedsUpdate: usunięcie przeszkody
        NeedsUpdate --> Ready: pełna wykonalna kontynuacja w ADMIN
        Ready --> Ready: kontynuacja lub kolejny przydział po pełnym Q
        Blocked --> Blocked: v0.9 jawna ograniczona próba czekania
    }
    state "Zawieszony" as Paused
    state "Porzucony" as Abandoned
    state "Osiągnięty" as Achieved
    Active --> Paused: pełna odpowiedź w ADMIN, powód i przegląd
    Active --> Abandoned: pełna odpowiedź w ADMIN
    Active --> Achieved: pełna odpowiedź w ADMIN i dowód wersji
    Paused --> Ready: wznowienie w ADMIN po kontroli warunków
    Paused --> Paused: ponowne zawieszenie z nowym przeglądem
    Paused --> Abandoned: pełna odpowiedź w ADMIN
    Paused --> Achieved: pełna odpowiedź w ADMIN i dowód wersji
    note right of Paused
        Termin przeglądu tworzy przyczynę w sprawie.
        Sam termin nie wznawia celu.
        Brak otwartego przydziału pracy.
    end note
```

To skrót stanów, nie pełna tabela zdarzeń. Każda odpowiedź musi pokrywać wszystkie przyczyny sprawy; przejścia mogą zostać odrzucone. Otwarcie karty nie wykonuje żadnego z nich. Wznowienie wymaga m.in. dostępnej pojemności i gotowych zależności. Zaległość jest cechą przydziału po D, a nie dodatkowym statusem celu.

Zmiana kryterium v0.8 tworzy nową wersję i zachowuje historię: gotowy cel wymaga aktualizacji działania, zablokowany pozostaje zablokowany, zawieszony pozostaje zawieszony. Nie jest piątym wynikiem decyzji i nie oznacza sukcesu starej wersji.

## 3. Przydział pracy i kolejka decyzji

```mermaid
flowchart TD
    Job["M: Jeden otwarty przydział celu: Q i D"] --> Work["Rzeczywista praca z wynikiem"]
    Work --> Full{"Wykonano całe Q?"}
    Full -->|nie| Same["Ten sam przydział i D"]
    Full -->|tak| Done["Zamknięcie: terminowo lub późno"]
    Done --> Next["Jeśli cel nadal aktywny: nowy przydział, D do teraz + T"]
    Same --> Late{"Przekroczono D?"}
    Late -->|tak| Overdue["Niewykonana część pozostaje; brak narastania kolejnego Q"]
    Overdue --> Local["Jedna sprawa celu, wiele przyczyn"]
    Other["Blokada / ocena strategii / przegląd zawieszenia"] --> Local
    Capacity["Niewykonalna pojemność"] --> Global["Jedna osobna sprawa globalna"]
    Local --> Queue["EDF zaleca; użytkownik wybiera sprawę"]
    Global --> Queue
    Queue --> Skip["Pominięcie / przypomnienie"]
    Skip --> Open["Sprawa otwarta; terminy bez zmian"]
    Queue --> Answer["Pełna odpowiedź w dostępnym ADMIN"]
    Answer --> Valid{"Wszystkie przyczyny i warunki spełnione?"}
    Valid -->|nie| Open
    Valid -->|tak| Closed["Zamknięcie sprawy i zastosowanie decyzji"]
    Open --> Breach["Po terminie: zapis naruszenia"]
    Closed --> History["Historia i wcześniejsze naruszenia pozostają"]
    Breach --> History
```

Zwykłe rozstrzygnięcie wymaga jednego ADMIN. Koszt nieskutecznej próby pozostaje założeniem modelu. Sprawa globalna blokuje przyjęcie nowych zobowiązań, ale sama kolejka nie blokuje całej niezależnej pracy. Jawne odwołanie przydziału, np. przy zawieszeniu, nie jest wykonaniem Q i nie usuwa dawnych naruszeń.

v0.10 dodatkowo zawiera **eksperymentalny pakiet**: przygotowanie w jednym ADMIN → kontrola aktualności → drugie ADMIN → atomowe zamknięcie sprawy globalnej i sprawy celu albo przerwanie bez częściowej naprawy. Relacja przeniesionej płatności do U6 jest nadal otwarta; diagram nie ustanawia tego wariantu jako domyślnej polityki.

## 4. Przeglądy GTD — widoczna luka i proponowane uzupełnienie

```mermaid
flowchart TD
    Daily["P: Krótka orientacja przed działaniem"] --> Session["P: Sesja przeglądu"]
    Periodic["P: Przegląd okresowy"] --> Session
    Return["P: Powrót po przerwie"] --> Session
    GoalReview["M: Termin przeglądu zawieszenia / sprawa celu"] -. może być obsłużona w .-> Session
    Session --> Portion["P: Mała porcja spraw"]
    Portion --> Inspect["Sprawdź sens, stan, następny krok i oczekiwanie"]
    Inspect --> Known{"Wystarcza informacji?"}
    Known -->|nie| Clarify["P: Jedno doprecyzowanie, zapis odpowiedzi"]
    Clarify --> Inspect
    Known -->|tak| Choose["Wybierz dalsze postępowanie"]
    Choose --> Read["S: Otwórz kartę / wybierz istniejące działanie"]
    Choose --> Resolve["M: Jeśli zmieniasz zobowiązanie — pełna decyzja"]
    Choose --> Defer["U7: Odłóż bez zamknięcia i zmiany terminu"]
    Read --> Checkpoint["P: Zapis miejsca przerwania przeglądu"]
    Resolve --> Checkpoint
    Defer --> Checkpoint
    Checkpoint --> Stop["P: Zakończ sesję bez wyczyszczenia wszystkiego"]
    Checkpoint --> Portion
    Stop -. późniejszy powrót .-> Session
```

**Istnieją w modelach:** przegląd statusów/zaległych spraw, termin przeglądu zawieszonego celu i decyzje wywoływane granicami blokady lub strategii. **Brakuje specyfikacji i implementacji:** pełnego okresowego przeglądu GTD, doboru porcji, zapisu sesji, wznowienia sesji i rozliczenia czasu całego przeglądu.

Nie każdy element przeglądu musi być sprawą wymagającą ADMIN. Sam ogląd listy lub checkpoint nie jest rozstrzygnięciem. Dobór pilnych spraw, częstotliwość i koszt sesji są do ustalenia. Ograniczenie liczby pokazanych elementów nie może ukrywać rzeczywistych pilnych konsekwencji.

## Co obejrzeć wspólnie

1. Czy przegląd jest właściwym wejściem do codziennej pracy, czy potrzebne jest też bezpośrednie wejście do karty?
2. Jak wybierać porcję, by ograniczać przeciążenie i jednocześnie nie gubić pilnych spraw?
3. Co dokładnie zapisywać przy przerwaniu przeglądu, żeby powrót nie wymagał ponownego czytania wszystkiego?

Te pytania wskazują luki projektu. Nie wymagają odpowiedzi naraz i nie są nowym formularzem dla użytkownika. Diagramy nie zmieniają U1–U7 ani statusu hipotez produktu.
