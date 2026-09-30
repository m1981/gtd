# Zakres pierwszego produktu GTD

Data: 2026-09-30. Wersja: 0.1. Status: **propozycja do przeglądu**. Dokument rozpoczyna opis wymagań funkcjonalnych metodą Alistaira Cockburna z „Writing Effective Use Cases”. Określa zakres, a nie wybór technologii, ekranów ani kompletne przypadki użycia.

## Wizja i cel

Znaczenia terminów i reguły pisania wymagań określa [słownik produktu](../glossary.md). W szczególności rozróżniamy wpis, działanie i projekt, propozycję i decyzję oraz sesję i ukończenie przeglądu.

Aplikacja dla jednej osoby pomaga przechwycić myśl, ustalić jej znaczenie, uporządkować sprawy, przejrzeć je i wybrać następne działanie. Zachowuje kontekst oraz miejsce przerwania, żeby po gorszym okresie można było wrócić bez ponownego opracowywania wszystkiego.

Sukcesem użytkownika jest odzyskanie orientacji i możliwość podjęcia świadomego działania. Wypełnienie formularza lub wyczyszczenie inboxu nie jest wymaganym wynikiem każdej sesji.

## Zakres projektowanego systemu

**Nazwa robocza systemu:** Osobisty asystent GTD.

**Design scope:** aplikacja jako całość, opisywana z zewnątrz — system black box. W granicy systemu są przechowywanie danych użytkownika, opracowanie i porządkowanie spraw, prowadzenie przeglądu oraz udostępnianie kontekstu działania. Nie opisujemy wewnętrznych komponentów jako aktorów.

**Główny aktor:** użytkownik zarządzający własnymi sprawami. Sam określa zamiary, potwierdza propozycje i deklaruje wykonanie. Rola administratora zespołu nie występuje w pierwszym zakresie.

**Aktor wspierający:** zewnętrzna usługa AI, jeśli użytkownik korzysta z pomocy. Usługa dostarcza propozycje; aplikacja odpowiada za ich prezentację, oznaczenie i zachowanie decyzji użytkownika. Brak usługi nie uniemożliwia ręcznej pracy.

Osoby wymienione w notatkach, np. uczestnicy wyjazdu, nie są użytkownikami ani aktorami aplikacji tylko z powodu występowania w treści. Ich dane są częścią informacji powierzonych systemowi. Osoba, na którą użytkownik czeka, nie otrzymuje w tej wersji wiadomości z aplikacji.

**Poziom przyszłych przypadków użycia:** przede wszystkim cele użytkownika (user goal), np. opracować zebraną sprawę albo przeprowadzić przegląd. Kliknięcie przycisku i odczyt z bazy nie będą samodzielnymi celami użytkownika. Przerwanie i ponowienie rozpatrzymy tam, gdzie rzeczywiście występują; nie mnożymy przypadków tylko dlatego, że istnieje techniczna operacja.

## Granica odpowiedzialności

```mermaid
flowchart LR
    User["Użytkownik"] -->|Wpisy, odpowiedzi, decyzje i deklaracje wykonania| System["Osobisty asystent GTD"]
    System -->|Zachowane sprawy, kontekst, propozycje i stan przeglądu| User
    System -->|Wybrany kontekst do pomocy| AI["Opcjonalna zewnętrzna usługa AI"]
    AI -->|Propozycja lub błąd| System
    User -->|Sam wykonuje pracę, kontaktuje się i kupuje| World["Świat poza aplikacją"]
```

System wspiera wybór i zapis. Nie wykonuje za użytkownika pracy w świecie zewnętrznym i nie potwierdza jej skuteczności na podstawie samego odhaczenia.

## Lista w zakresie i poza zakresem

Oznaczenie „W” oznacza zakres proponowanej pierwszej wersji, nie funkcję już wykonaną. „Poza” nie oznacza, że funkcja jest nigdy niepotrzebna. Identyfikatory SC służą odwoływaniu się do granic, nie są numerami przypadków użycia.

| ID | Temat i granica | W | Poza |
| --- | --- | :---: | :---: |
| SC-01 | Szybki zapis tekstowej myśli do inboxu, bez obowiązkowego celu, projektu, tagów czy oszacowania czasu. | ✓ | |
| SC-02 | Opracowanie pojedynczego wpisu: ustalenie znaczenia i decyzja, czy to działanie, projekt, oczekiwanie, kiedyś/może, materiał czy rzecz do odrzucenia. | ✓ | |
| SC-03 | Opcjonalna pomoc AI w doprecyzowaniu i propozycji następnego kroku; korekta i zatwierdzenie przez użytkownika. | ✓ | |
| SC-04 | Samodzielne przyjmowanie przez AI zobowiązań, zamykanie spraw, wysyłanie wiadomości, zakupy i rezerwacje. | | ✓ |
| SC-05 | Proste projekty: oczekiwany rezultat, znany następny krok, materiały; opcjonalny związek z celem. Działanie może istnieć bez projektu, projekt bez formalnego celu. | ✓ | |
| SC-06 | Pełny plan projektu generowany automatycznie, zarządzanie portfelem, rozbudowane hierarchie celów, graf zależności i optymalizacja zasobów. | | ✓ |
| SC-07 | Oczekiwanie z zapisaną informacją, na co lub na kogo czekamy; kiedyś/może; materiały i ręczne odnalezienie własnych spraw. | ✓ | |
| SC-08 | Zapis i widoczność rzeczywistych terminów podanych przez użytkownika, w tym spraw po terminie. | ✓ | |
| SC-09 | Kalendarz zewnętrzny, planowanie slotów, automatyczne przekładanie terminów, powiadomienia push i cykliczne zadania. | | ✓ |
| SC-10 | Ręcznie rozpoczynany przegląd GTD: inbox, terminy, projekty i działania, oczekiwanie, kiedyś/może. Użytkownik może ograniczyć sesję do porcji i później kontynuować. | ✓ | |
| SC-11 | Zapamiętanie miejsca przeglądu, widoczność spraw pozostałych i pominiętych; przerwanie sesji nie oznacza ukończenia całego przeglądu. | ✓ | |
| SC-12 | Wybór istniejącego działania i odzyskanie kontekstu: po co, na czym skończono, zapisany pierwszy krok oraz materiały. | ✓ | |
| SC-13 | Zapis wyniku lub przerwania pracy i kontekstu powrotu; oznaczenie ukończenia, oczekiwania, odłożenia lub rezygnacji. Zamknięcie projektu wymaga decyzji użytkownika. | ✓ | |
| SC-14 | Edycja własnych zapisów i skorygowanie omyłkowego oznaczenia wykonania; zachowanie oryginalnej notatki i podstawowej historii zmian. | ✓ | |
| SC-15 | Trwałe zachowanie notatki i doprecyzowania także przed klasyfikacją, powrót po zamknięciu aplikacji, eksport własnej kopii i jej odtworzenie w obsługiwanym formacie. | ✓ | |
| SC-16 | Synchronizacja/import Todoist, poczty i kalendarzy, automatyczne zbieranie danych, głos, załączniki binarne i współdzielenie między osobami. | | ✓ |
| SC-17 | Konta zespołowe, role i uprawnienia wielu użytkowników, synchronizacja wielu urządzeń i publiczna usługa SaaS. | | ✓ |
| SC-18 | Obowiązkowe Q/T, sloty ADMIN, automatyczna kolejka naruszeń, pakiety naprawy pojemności i formalna księga zobowiązań. | | ✓ |
| SC-19 | Gamifikacja, specjalny moduł zakupów, prognoza zakończenia projektu i AI Coach oceniający produktywność. Zwykłe zadanie zakupu nadal mieści się w SC-02. | | ✓ |
| SC-20 | Diagnoza i terapia ADHD, automatyczna ocena stanu psychicznego oraz gwarancja osiągnięcia celów. | | ✓ |

SC-14 doprecyzowuje minimalną możliwość poprawienia danych potrzebną w codziennym użyciu; nie wprowadza rozbudowanego audytu eksperymentalnego modelu. SC-15 dotyczy odtworzenia własnej kopii, nie importu dowolnych cudzych formatów.

## Zasady wspólne dla przyszłych przypadków użycia

- Użytkownik może zatrzymać opracowanie wpisu lub przegląd i wrócić do zachowanego miejsca. Brak decyzji nie jest traktowany jako decyzja o wykonaniu lub usunięciu.
- Fakty podane przez użytkownika, brak informacji i propozycje systemu pozostają rozróżnialne. Nieznany budżet nie staje się zerowym budżetem.
- Potwierdzenie czytelności karty nie oznacza akceptacji proponowanego zadania. Praca nad działaniem nie oznacza automatycznie osiągnięcia celu.
- Ręczny zapis, opracowanie i przegląd są dostępne bez AI. Zakres danych wysyłanych do usługi musi być określony; nie wysyłamy domyślnie całej bazy.
- Przegląd nie wymaga, żeby każda sprawa została wykonana. Powinien pokazać, które sprawy przejrzano, a które nadal wymagają uwagi.

To zasady do rozwinięcia jako warunki i gwarancje konkretnych przypadków, nie kompletna specyfikacja jakości, bezpieczeństwa lub trwałości.

## Czego ten dokument jeszcze nie rozstrzyga

Nie wybieramy ekranów, języka programowania, silnika bazy, dostawcy AI ani wielkości porcji przeglądu. Pomysły techniczne z [pierwszego produktu](../first-product.md) pozostają propozycjami. Wymagania funkcjonalne opisujemy poprzez cel aktora i obserwowalną odpowiedź systemu.

Lista **aktor → cel → priorytet** została zapisana w [katalogu celów](01-actor-goals.md), ograniczonym do tematów „W”. Powstały również [krótkie opisy przypadków](02-use-case-briefs.md). Zapisano [pełny UC-01](UC-01-capture-thought.md): wyzwalacz, warunki wstępne, gwarancje, scenariusz główny, rozszerzenia i kryteria akceptacji. Nie przenosimy automatycznie wszystkich eksperymentalnych REQ do tej listy.

## Podstawa metody i projektu

Cockburn zaleca rozpoczynanie określania zakresu od wizji, granicy projektowanego systemu, listy in/out oraz listy aktorów i celów. Zakres funkcjonalny opisuje oferowane usługi, a design scope określa, jaki system projektujemy. Tu wykonujemy pierwszy krok, nie pełny katalog przypadków. Źródło: [Alistair Cockburn, Use Cases: Defining Scope, fragment Writing Effective Use Cases](https://www.informit.com/articles/article.aspx?p=26061).

Źródła projektu: [propozycja produktu](../first-product.md), [przegląd wcześniejszego MVP](../legacy-mvp-review.md), [potrzeby użytkownika zachowane w eksperymencie](../../experiment/gtd-potrzeby-uzytkownika-adhd-v1.md). Historyczne ustalenia pozostają w archiwum; obecny zakres jest świadomie mniejszą propozycją do przeglądu.
