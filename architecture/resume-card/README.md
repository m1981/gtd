# Architektura i struktury danych karty wznowienia

Data: 2026-09-27. Status: **propozycja techniczna 0.1**. Zakres: pierwszy fragment odczytu karty, nie schemat całej aplikacji GTD. Materiał bazowy: [wymagania](../../requirements/resume-card/requirements.md), [przegląd](../../requirements/resume-card/review.md). Nie ma jeszcze implementacji ani wyników testów produktu.

## Decyzja na potrzeby przykładu

Początkowy adapter odczytuje wersjonowany JSON. Logika karty otrzymuje jeden spójny obraz danych i tworzy osobny model widoku. Interfejs nie modyfikuje danych przez tę ścieżkę. Port repozytorium pozwala później podmienić JSON na bazę relacyjną bez zmiany reguł projekcji. Nie wymaga to mikroserwisów ani osobnego serwera: komponenty mogą być modułami jednego programu.

- [Dane źródłowe](source.example.json) — relacje i pochodzenie informacji.
- [Oczekiwany model widoku](view.example.json) — ręcznie przygotowany przykład wyniku, nie wynik działającego programu.
- [Diagram Mermaid](architecture.mmd) — architektura wykonania i osobny tor weryfikacji.

Nie wybrano frameworka, silnika bazy ani biblioteki testów. JSON jest konkretną strukturą przykładową, nie formalnym JSON Schema ani kompletnym kontraktem API.

## Struktura źródłowa i możliwe tabele

| Kolekcja / przyszła tabela | Pola i relacje | Znaczenie |
| --- | --- | --- |
| `goals` | `id`, `title`, `status`, `current_version` | Przyjęte cele; statusy muszą pozostać zgodne z modelem domenowym. |
| `goal_versions` | `goal_id`, `version`, `criterion`, `created_at` | Klucz złożony `(goal_id, version)`; niezmienna historia kryteriów. |
| `projects` | `id`, `title`, `goal_id`, `goal_contribution` | Projekt i zapisany związek z celem. |
| `actions` | `id`, `revision`, `kind`, `title`, `original_text`, `project_id`, `purpose`, `source` | `kind` przyjmuje `idea` lub `action`; pomysł nie staje się automatycznie zobowiązaniem. `project_id` i `purpose` mogą być null. |
| `context_notes` | `id`, `action_id`, `recorded_at`, `event_date`, `context`, `text`, `source` | Dopisywane notatki; `event_date` może pozostać nieznane. |
| `next_steps` | `id`, `action_id`, `recorded_at`, `context`, `text`, `state`, `source`, `accepted_at` | Rozróżnienie propozycji (`proposed`) i jawnie przyjętego kroku (`accepted`). Akceptacja kroku nie aktywuje celu. |
| `resources` | `id`, `action_id`, `label`, `uri` | Zapisane odnośniki; projekcja nie pobiera ani nie otwiera zasobów. |
| `facts` | `id`, `action_id`, `key`, `value`, `state` | Minimalny zapis danych do przykładu rozmowy. Nie jest projektem uniwersalnej bazy faktów. |

`context` zawiera `project_id`, `goal_id`, `goal_version` zapisane w chwili utrwalenia informacji. Pozwala zachować dawny kontekst po zmianie powiązań. W proponowanym przykładzie wszystkie trzy wartości mogą być null. W wersji relacyjnej można rozwinąć je w osobne kolumny.

### Reguły integralności do implementacji

1. Identyfikatory są unikalne w swojej kolekcji. Notatki mają dodatnie całkowite ID; daty zapisu są chwilami UTC. Ostatnia notatka to maksimum `(recorded_at, id)` dla wybranego działania.
2. `action_id` w notatkach, krokach, materiałach i faktach musi wskazywać istniejący rekord. Aktualne niepuste powiązania projektu/celu powinny mieć poprawne referencje. Import z błędną referencją należy oznaczyć jako niekompletny; widok nie może wymyślić brakującej nazwy.
3. Bieżąca wersja celu wskazuje istniejący `goal_versions`. Historyczne odniesienia pozostają zachowane. Nie implementujemy tu usuwania ani korekt rekordów.
4. Dla działania dopuszczamy w tej próbce najwyżej jeden zapis `next_steps`. Zastępowanie, odrzucanie i historia kolejnych propozycji wymagają osobnego kontraktu zapisu przed rozbudową funkcji.
5. `proposed` ma `accepted_at=null`; `accepted` wymaga daty oraz dowodu jawnej akceptacji w przyszłym mechanizmie zapisu. Sama pozytywna ocena czytelności karty nie jest akceptacją zadania.
6. Stan kontekstu w widoku: `current` przy zgodnych kompletnych referencjach, `stale` przy rozbieżności kompletnych referencji, `unresolved` przy braku danych potrzebnych do porównania. Stan oceniamy osobno dla notatki i kroku.
7. Odczyt, zamknięcie i ponowienie odczytu nie zmieniają żadnych danych domenowych. Adapter i projekcja nie mają operacji zapisu. Test integracyjny musi to dodatkowo sprawdzić; sam diagram nie jest dowodem.
8. `null` dla budżetu oznacza kwotę nieznaną, nie zero. Liczby dzieci/dorosłych w tym przykładzie są nieujemnymi liczbami całkowitymi.

Są to planowane ograniczenia, nie ograniczenia już egzekwowane przez bazę lub walidator.

## Przypadek z rozmowy i granice wnioskowania

Przykład utrwala podany pomysł wyjazdu do atrakcji Harry’ego Pottera pod Londynem, nieznany budżet oraz skład do oszacowania: **6 dzieci i 4 dorosłych**. Nie przesądza nazwy obiektu, cen, daty ani rezerwacji. Cel i projekt pozostają nieutworzone — ich utworzenie nie wynika automatycznie z rozmowy o pomyśle.

Zdanie o potrzebie budżetu jest syntezą wypowiedzi użytkownika. Oszacowanie ceny wejścia jest propozycją asystenta. Wypowiedź „wiedzialbym” potwierdza deklarowaną zrozumiałość pokazanej karty, nie przyjęcie zobowiązania ani skuteczność powrotu po miesiącu. Nie zmieniamy jej w status `accepted` następnego kroku.

`recorded_at` jest datą utrwalenia danych w tym artefakcie; oryginalna data zdarzenia nie jest znana (`event_date=null`). Liczba ośmiu dzieci w gospodarstwie domowym nie jest składem tego wyjazdu i nie trafia do jego liczników.

## Kontrakt odczytu

Operacja logiczna `get_resume_card(action_id)` zwraca dane widoku albo wynik `not_found`. Nie projektujemy jeszcze HTTP. Wynik zawiera `source_snapshot_id`, by wskazywał obraz źródeł użyty w projekcji. UI korzysta z tego samego wyniku dla całej karty, zamiast niezależnie mieszać wersje poszczególnych rekordów.

Model widoku jest pochodny i nie jest drugim źródłem prawdy. W docelowej implementacji nie zapisujemy go jako niezależnie edytowalnej karty. Jeśli kiedyś pojawi się cache, wymaga reguły unieważniania po zmianie źródeł.

Nie zamieszczamy tu tabel przydziałów, decyzji i rozliczeń ADMIN. Należą do szerszego modelu GTD. Fragment karty nie ma uprawnień do ich zmiany; przyszły test ochrony stanu musi objąć cały magazyn domenowy, a nie tylko kolekcje z przykładu.

## Powiązanie z wymaganiami i potrzebne zmiany

| Element projektu | Powiązane wymagania | Zakres / luka |
| --- | --- | --- |
| Cel, projekt i sens działania | REQ-RESUME-001 | Przykład pomysłu bez formalnego celu wprowadza dodatkowe `purpose`; wymaga przeglądu kontraktu. |
| Wybór ostatniej notatki | REQ-RESUME-002 | Zachowuje regułę maksimum. Reguła pustego ostatniego wpisu nadal do doprecyzowania. |
| Braki i kontekst | REQ-RESUME-003, REQ-RESUME-006 | `unresolved` nie udaje zgodności wersji. |
| Port odczytu i czysta projekcja | REQ-RESUME-004 | Testy niezmienności dopiero do wykonania. |
| Propozycja kroku i materiały | REQ-RESUME-005 | Jawne `proposed/accepted` jest rozszerzeniem wymagającym nowej rewizji AC/TC. |
| Wejście bez przeglądu inboxu | REQ-RESUME-007 | Nie wymaga wczytania ani opracowania inboxu; test UI dopiero do wykonania. |

To szkic architektury do oceny. Nie zmieniono po cichu wymagań 0.1 ani nie uznano powiązanych testów za zaliczone. Następnie należy uzgodnić te różnice, poprawić właściwe rewizje wymagań i dopiero implementować projekcję oraz widok.
