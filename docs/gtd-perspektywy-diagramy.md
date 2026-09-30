# GTD z sześciu perspektyw

Sześć uzupełniających się diagramów opisuje cele, proces decyzji, informacje, cykl życia zadań, wybór działania i kontrolę aktualności systemu. Diagramy zapisano w składni Mermaid.

Dokument uzupełnia [opis metody GTD](gtd-metoda-i-diagram.md) i [słownik pojęć](glossary.md). Modele danych i stanów są propozycjami projektowymi dla aplikacji, a nie obowiązkowymi elementami metody GTD.

| Perspektywa | Diagram | Główne pytanie |
|---|---|---|
| Cele i odpowiedzialność | Mapa horyzontów GTD | Dlaczego podejmuję te działania? |
| Proces | Diagram przepływu decyzji | Co zrobić z każdą nową sprawą? |
| Informacje | Model pojęciowy i relacje | Jak łączą się projekty, działania i materiały? |
| Cykl życia | Diagram stanów | Co oznacza aktualny stan zadania? |
| Codzienna praca | Diagram wyboru działania | Co mogę i powinienem zrobić teraz? |
| Kontrola | Diagram przeglądu tygodniowego | Czy system nadal odzwierciedla moje zobowiązania? |

## 1. Mapa horyzontów — od sensu do działania

Pokazuje powiązanie codziennej pracy z odpowiedzialnością i celami. Przydaje się przy ustalaniu ważności oraz podejmowaniu decyzji o przyjęciu lub odrzuceniu projektu.

Strzałki oznaczają wpływ na niższy poziom, a nie obowiązkową hierarchię folderów. Model odpowiada horyzontom opisanym w [oficjalnym omówieniu wyboru działań](https://gettingthingsdone.com/2023/01/choosing-what-to-do/).

```mermaid
flowchart TD
    A["Sens i zasady<br/>Dlaczego działam i czym się kieruję?"]
    B["Wizja<br/>Jak ma wyglądać pożądana przyszłość?"]
    C["Cele<br/>Jakie rezultaty chcę osiągnąć?"]
    D["Obszary odpowiedzialności<br/>O co stale dbam?"]
    E["Projekty<br/>Jakie konkretne rezultaty realizuję?"]
    F["Działania i kalendarz<br/>Co robię w praktyce?"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

Przykład: obszar „Zdrowie” jest trwałą odpowiedzialnością, projekt „Wykonany przegląd stomatologiczny” ma zakończenie, a działanie „Zadzwonić do gabinetu” jest konkretnym krokiem.

## 2. Diagram decyzyjny — obsługa nowej sprawy

Ta perspektywa jest podstawą projektowania obsługi Inbox. Diagram jest praktyczną adaptacją [oficjalnego przepływu GTD](https://gettingthingsdone.com/wp-content/uploads/2014/10/PDF_1st_edition_GTD_audiobook.pdf). Przerywane połączenia oznaczają ponowne rozpatrzenie sprawy.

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
    H -.->|Decyzja o podjęciu| C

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
```

Diagram służy do sprawdzania kompletności procesu: każda przetworzona sprawa powinna mieć świadomie określony dalszy los. Projekt oraz przypomnienia o jego działaniach funkcjonują równolegle. Regułę dwóch minut stosuje się podczas wyjaśniania spraw.

## 3. Model pojęciowy — informacje i ich relacje

Pokazuje znaczenie obiektów w aplikacji. Poniżej propozycja modelu domenowego wynikająca z metody; nie jest to jeszcze schemat bazy danych ani kompletny model wszystkich funkcji aplikacji.

```mermaid
erDiagram
    OBSZAR }o--o{ PROJEKT : "nadaje kontekst"
    PROJEKT o|--o{ DZIALANIE : "obejmuje"
    PROJEKT o|--o{ MATERIAL : "ma materialy"
    DZIALANIE }o--o{ KONTEKST : "wymaga"
    DZIALANIE ||--o{ OCZEKIWANIE : "moze powodowac"
    OSOBA o|--o{ OCZEKIWANIE : "jest adresatem"
    DZIALANIE o|--o{ PRZYPOMNIENIE : "ma przypomnienia"

    OBSZAR {
        string nazwa
    }
    PROJEKT {
        string nazwa
        string oczekiwany_rezultat
    }
    DZIALANIE {
        string opis_czynnosci
        string status
    }
    KONTEKST {
        string nazwa
    }
    OCZEKIWANIE {
        string oczekiwany_rezultat
        date data_kontroli
    }
    OSOBA {
        string nazwa
    }
    MATERIAL {
        string tytul
        string lokalizacja
    }
    PRZYPOMNIENIE {
        datetime pokaz_po
    }
```

W tej propozycji działanie może istnieć bez projektu. „Oczekiwanie” jest osobnym zapisem, ponieważ wykonanie czynności „Wyślij prośbę o wycenę” nie oznacza jeszcze otrzymania wyceny.

Model dopuszcza projekt bez działań podczas jego tworzenia. Kontrolę aktywnych projektów bez określonego dalszego kroku powinien zapewniać przegląd.

## 4. Diagram stanów — cykl życia zadania

Pomaga jednoznacznie określić działanie przycisków oraz znaczenie filtrów. To propozycja zachowania aplikacji, ponieważ GTD nie narzuca takiego zestawu statusów.

```mermaid
stateDiagram-v2
    [*] --> Otwarte: Utworzenie działania

    Otwarte --> W_toku: Rozpoczęcie
    Otwarte --> Wykonane: Wykonanie bez śledzenia rozpoczęcia
    Otwarte --> Anulowane: Rezygnacja

    W_toku --> Otwarte: Przerwanie pracy
    W_toku --> Wykonane: Potwierdzenie wykonania
    W_toku --> Anulowane: Rezygnacja

    Wykonane --> [*]
    Anulowane --> [*]
```

Status realizacji, gotowość i termin to różne informacje. Zadanie „Otwarte” może czekać na zakończenie zależności. Termin końcowy nie oznacza rozpoczęcia pracy. Delegowanie wymaga śledzenia oczekiwanego rezultatu.

Dla projektów warto przygotować osobny diagram stanów, ponieważ ukończenie pojedynczego zadania nie oznacza osiągnięcia rezultatu projektu.

## 5. Diagram wyboru działania — codzienna praca

Przedstawia sposób przechodzenia od dostępnych działań do świadomego wyboru. Kontekst, czas, energia i ważność pochodzą z [kryteriów GTD](https://gettingthingsdone.com/2023/01/choosing-what-to-do/); sprawdzanie zależności jest ich uzupełnieniem na potrzeby aplikacji.

```mermaid
flowchart TD
    A["Sprawdź kalendarz i bieżące zobowiązania"]
    B{"Czy teraz przypada zobowiązanie<br/>wymagające działania?"}
    C["Podejmij działanie wynikające z kalendarza"]
    D["Przejrzyj najbliższe działania"]
    E["Uwzględnij gotowość i zależności"]
    F["Wybierz działania pasujące do kontekstu"]
    G["Uwzględnij dostępny czas"]
    H["Uwzględnij dostępną energię"]
    I{"Czy są odpowiednie działania?"}
    J["Wybierz według ważności"]
    K["Wykonaj działanie"]
    L["Dostosuj plan, warunki lub odpocznij"]

    A --> B
    B -->|Tak| C
    B -->|Nie| D
    D --> E --> F --> G --> H --> I
    I -->|Tak| J --> K
    I -->|Nie| L
```

Ten diagram jest podstawą widoku „Co teraz?”. Aplikacja może zawężać listę dostępnych działań, pozostawiając użytkownikowi ocenę ich ważności.

## 6. Diagram przeglądu tygodniowego — utrzymanie aktualności

Pokazuje mechanizm wykrywania braków: nieprzetworzonych spraw, zapomnianych oczekiwań i projektów bez dalszego kroku. Opiera się na [oficjalnym przeglądzie tygodniowym GTD](https://gettingthingsdone.com/wp-content/uploads/2016/04/GTD-WeeklyReview.pdf).

```mermaid
flowchart TD
    A["Rozpocznij przegląd"]
    B["Zbierz luźne notatki i sprawy z głowy"]
    C["Wyjaśnij zawartość Inbox"]
    D["Sprawdź działania oraz miniony i przyszły kalendarz"]
    E["Sprawdź oczekiwania i potrzebne przypomnienia"]
    F["Przejrzyj każdy aktywny projekt"]
    G{"Czy rezultat został osiągnięty?"}
    H["Zamknij projekt"]
    I{"Czy dalszy krok jest określony?"}
    J["Ustal działanie, oczekiwanie<br/>lub krok w kalendarzu"]
    K["Przejdź do kolejnego projektu"]
    L["Przejrzyj Kiedyś / Może oraz checklisty"]
    M["Zapisz nowe pomysły i decyzje"]
    N["Zakończ przegląd"]

    A --> B --> C --> D --> E --> F
    F --> G
    G -->|Tak| H --> K
    G -->|Nie| I
    I -->|Tak| K
    I -->|Nie| J --> K
    K -->|Pozostały projekty| F
    K -->|Wszystkie sprawdzone| L
    L --> M --> N
```

## Zastosowanie przy projektowaniu aplikacji

Prace nad specyfikacją aplikacji warto zacząć od diagramu decyzji, modelu pojęciowego i diagramów stanów. Pozwolą ustalić reguły biznesowe przed projektowaniem ekranów Streamlit.

Diagramy wyboru działania i przeglądu posłużą następnie do zaprojektowania dwóch podstawowych sposobów korzystania z systemu: wykonywania pracy i porządkowania zobowiązań.
