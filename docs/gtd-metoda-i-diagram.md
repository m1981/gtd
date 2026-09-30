Tak. Z perspektywy analizy biznesowej **GTD to proces zamieniania spraw, które zajmują uwagę, w konkretne decyzje i działania**. Aplikacja wspierająca tę metodę powinna pomagać odpowiedzieć: co to jest, czy wymaga działania, jaki jest następny krok i kiedy warto do niego wrócić.

GTD — *Getting Things Done*, autorstwa Davida Allena — opiera się na zapisywaniu zobowiązań w zaufanym systemie i regularnym aktualizowaniu go. Dzięki temu nie trzeba stale pamiętać o wszystkich otwartych sprawach. [Oficjalny opis GTD](https://gettingthingsdone.com/what-is-gtd/)

**Jak działa metoda**

GTD obejmuje pięć powtarzanych etapów:

| Etap | Co robi użytkownik | Efekt |
|---|---|---|
| **Zbieraj — Capture** | Zapisuje pomysły, prośby, problemy i zobowiązania. | Sprawy trafiają do skrzynki wejściowej — Inbox. |
| **Wyjaśniaj — Clarify** | Ustala znaczenie sprawy, oczekiwany rezultat i potrzebne działanie. | Wie, co z daną sprawą zrobić. |
| **Organizuj — Organize** | Umieszcza przypomnienia i materiały w odpowiednich miejscach. | Powstają aktualne listy działań, projektów i oczekiwań. |
| **Przeglądaj — Reflect** | Regularnie sprawdza kompletność i aktualność systemu. | Może ufać zapisanym informacjom. |
| **Działaj — Engage** | Wybiera i wykonuje odpowiednie działanie. | Sprawy posuwają się do przodu. |

Te etapy tworzą stały cykl pracy. [Pięć etapów GTD](https://gettingthingsdone.com/what-is-gtd/)

Najważniejsze rozróżnienie dotyczy **projektu i najbliższego działania**. Projekt opisuje rezultat wymagający więcej niż jednego kroku, np. „Uruchomiona strona firmowa”. Najbliższe działanie opisuje konkretną czynność, którą można już wykonać, np. „Wysłać do Anny prośbę o aktualne logo”. Projekt oraz przypomnienie o działaniu funkcjonują równolegle. [Schemat przepływu GTD](https://gettingthingsdone.com/wp-content/uploads/2014/10/PDF_1st_edition_GTD_audiobook.pdf)

**Diagram procesu w Mermaid**

Poniżej praktyczna adaptacja przepływu GTD. Przerywane połączenia oznaczają przegląd i ponowne rozpatrzenie sprawy.

```mermaid
flowchart TD
    A["Nowa sprawa: pomysł, prośba, problem"] --> B["Zapisz w Inbox"]
    B --> C["Wyjaśnij: co to jest?"]
    C --> D{"Czy wymaga działania?"}

    D -->|Nie| E{"Co zrobić ze sprawą?"}
    E -->|Niepotrzebna| F["Usuń"]
    E -->|Przydatna informacja| G["Materiały referencyjne"]
    E -->|Może później| H["Kiedyś / Może"]
    E -->|Wróć w określonym dniu| I["Przypomnienie na przyszłość"]
    I -.->|W ustalonym dniu| C

    D -->|Tak| J{"Czy rezultat wymaga wielu działań?"}
    J -->|Tak| K["Zapisz projekt i oczekiwany rezultat"]
    J -->|Nie| L["Określ najbliższe konkretne działanie"]
    K --> L

    L --> M{"Czy zajmie mniej niż 2 minuty?"}
    M -->|Tak| N["Wykonaj teraz"]
    M -->|Nie| O{"Czy powinien zrobić to ktoś inny?"}

    O -->|Tak| P["Deleguj i zapisz na liście Oczekuję"]
    O -->|Nie| Q{"Czy trzeba wykonać w konkretnym dniu lub czasie?"}

    Q -->|Tak| R["Kalendarz"]
    Q -->|Nie| S["Lista Najbliższe działania"]

    S --> T["Wybierz według kontekstu, czasu, energii i ważności"]
    R --> U["Wykonaj w odpowiednim terminie"]
    T --> U

    N --> V["Odnotuj wykonanie"]
    U --> V
    P --> W["Sprawdź otrzymany rezultat"]
    W --> X{"Czy sprawa lub projekt jest zakończony?"}
    V --> X

    X -->|Tak| Y["Zamknij sprawę lub projekt"]
    X -->|Nie| L

    Z["Przegląd tygodniowy"] -.-> B
    Z -.-> K
    Z -.-> P
    Z -.-> R
    Z -.-> S
    Z -.-> H
    H -.->|Decyzja o podjęciu| C
```

Regułę dwóch minut stosuje się podczas wyjaśniania spraw. Kalendarz służy działaniom związanym z konkretnym dniem lub godziną; pozostałe trafiają na listy najbliższych działań. [Oficjalny diagram GTD](https://gettingthingsdone.com/wp-content/uploads/2014/10/PDF_1st_edition_GTD_audiobook.pdf)

Wybierając działanie, uwzględniasz kolejno: **kontekst** — dostępne miejsce, narzędzia lub osoby; **czas**; **energię**; oraz **ważność** wynikającą z celów i odpowiedzialności. [Kryteria wyboru działania](https://gettingthingsdone.com/2023/01/choosing-what-to-do/)

Przegląd tygodniowy obejmuje porządkowanie Inbox, sprawdzenie kalendarza, projektów, działań, oczekiwań i listy „Kiedyś / Może”. To moment na wychwycenie brakujących kroków i nieaktualnych zobowiązań. [Oficjalna lista przeglądu tygodniowego](https://gettingthingsdone.com/wp-content/uploads/2016/04/GTD-WeeklyReview.pdf)

**Co z tego wynika dla projektowania aplikacji**

Jako analityk wymagań zaproponowałbym następujące reguły funkcjonalne. To rekomendacje projektowe wynikające z metody:

| Reguła | Oczekiwane zachowanie systemu |
|---|---|
| Szybkie przechwytywanie | Dodanie do Inbox wymaga tylko treści; projekt i termin są opcjonalne. |
| Świadome przetwarzanie | Sprawa opuszcza Inbox po zapisaniu decyzji o jej dalszym losie. |
| Rozdzielenie projektu i działania | Projekt ma oczekiwany rezultat; działania mogą być z nim powiązane. |
| Gotowość do wykonania | Działanie zależne od niezakończonego kroku nie pojawia się jako gotowe. |
| Kontrola oczekiwań | Delegowanie zapisuje, od kogo i na jaki rezultat czekamy. |
| Rzetelne daty | System rozróżnia termin końcowy, umówiony czas wykonania i datę przypomnienia. |
| Wykrywanie zastoju | Przegląd wskazuje aktywne projekty bez działania, oczekiwania lub zaplanowanego kroku. |
| Trwałość informacji | Zapisane sprawy pozostają dostępne po zamknięciu i ponownym uruchomieniu aplikacji. |

Dla aplikacji w Pythonie i Streamlit naturalnymi widokami byłyby: **Inbox, Wyjaśnianie, Najbliższe działania, Projekty, Oczekuję, Kalendarz, Kiedyś / Może, Materiały oraz Przegląd tygodniowy**. Logikę decyzji i przejść między nimi warto umieścić w osobnej warstwie Pythona, a Streamlit wykorzystać do prezentacji i obsługi użytkownika.
