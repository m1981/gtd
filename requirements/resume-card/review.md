# R1 — przegląd i minimalny wariant karty wznowienia

Data: 2026-09-15. Status: **analiza dokumentów wykonana; przegląd z użytkownikiem rozpoczęty, bez odpowiedzi i bez wyniku próby**. Materiał bazowy: [wymagania 0.1, rewizja 1](requirements.md), [scenariusze](resume-card.feature), [plan UX](validation.md). Plan całości: [roadmapa R1–R7](../../ROADMAP.md).

## Cel pierwszego zadania

Ustalić najmniejszą kartę, która pozwoli odzyskać kontekst jednej sprawy. Nie rozpisujemy teraz całego inboxu ani nowych projektów. Nie wybieramy jeszcze frameworka i generatora raportu.

Użytkownik został poproszony o jedną rzeczywistą lakoniczną notatkę, bez przygotowywania opisu celu lub planu. Do czasu odpowiedzi używamy syntetycznego przykładu kopii zapasowej. Nie traktujemy go jako obserwacji zachowania użytkownika.

## Wynik przeglądu wymagań

| Ustalenie | Znaczenie | Dalsze działanie |
| --- | --- | --- |
| REQ-001 wymaga sensu i powiązań, ale pełna hierarchia plus numer wersji może zajmować uwagę przed rozpoczęciem. | Spójność danych i czytelność widoku to różne kwestie. | Zachować powiązania, spróbować krótkiego zdania „Po co?”; nazwę projektu pokazać pomocniczo. Jeżeli wersję ukryjemy w szczegółach, zrewidować REQ-001 i TC-001 zamiast twierdzić, że dotychczasowy kontrakt jest spełniony. |
| REQ-002 ma precyzyjny wybór notatki, ale „ostatni zapis” nie oznacza najlepszego streszczenia stanu. | Ostatnia notatka może brzmieć „sprawdź później” i nie umożliwiać wznowienia. | Zachować regułę odczytu do próby, osobno ocenić jakość i koszt przygotowania notatki. Nie dopisywać automatycznego streszczania bez nowej hipotezy i testów. |
| REQ-003 potrafi pokazać sześć różnych braków. | Widok samych braków może odtworzyć poczucie zaległego formularza. | W makiecie stosować neutralne komunikaty, bez obowiązku uzupełnienia. Sprawdzić przede wszystkim brak następnego kroku i brak sensu projektu. |
| REQ-004 chroni stan niezależnie od formy karty. | Odczyt nie jest decyzją ani pracą. | Zachować jako warunek każdej wersji, w tym przy celu zawieszonym. |
| REQ-005 obejmuje krok i materiały. | Przepisanie linków lub kroku przez użytkownika może kosztować więcej, niż karta oszczędza. | Pokazywać istniejące dane. W pierwszej próbie nie wymagać ich ponownego wpisywania ani pełnego planu. |
| REQ-006 wymaga widocznych historycznych identyfikatorów. | Identyfikatory pomagają audytowi, ale mogą być nieczytelne dla użytkownika. | Propozycja: prosty komunikat o dawnej wersji i szczegóły na żądanie. Zmiana wymaga rewizji REQ-006 i TC-008–010; na razie jest propozycją do przeglądu. |
| REQ-007 pozwala wejść mimo inboxu i zawieszenia. | To potrzebna ochrona powrotu; sama karta nie rozwiązuje konfliktów. | Zachować. Wariant zawieszony pokazuje status i nie sugeruje, że zapisany krok wolno już wykonać. |
| Słownik definiuje pusty tekst notatki jako brak, a REQ-002 nakazuje wybrać ostatni wpis. | Nie określono, czy pusty najnowszy wpis ma ukryć starszy niepusty. TC-004 sprawdza usunięcie notatek, ale nie tę sytuację. | Propozycja dla następnej rewizji: wybrać ostatni wpis; pusty tekst pokazać jako „Ostatni zapis nie zawiera opisu”, bez cichego cofania do starszej treści. Dopisać scenariusz po wyborze reguły. |
| TC-RESUME-005 i TC-RESUME-010 sprawdzają braki powiązań, ale różny jest zakres kontroli nieaktualności. | Istnienie tagów i macierzy nie gwarantuje wszystkich kombinacji AC. | Przy automatyzacji rozszerzyć TC-010 o brak celu, a nie wyłącznie brak projektu; uwzględnić dawny krok przy aktualnej notatce oraz odwrotnie. |

To przegląd specyfikacji, nie wykonanie testów. Wersja 0.1 wymagań i jej scenariusze pozostają zachowane jako punkt odniesienia. Nie oznaczamy nowych propozycji jako zatwierdzonych ani istniejących AC jako zweryfikowanych.

## Minimalny wariant do pierwszej próby — propozycja M1

Cztery informacje w głównym widoku:

1. **Po co?** Jedno zapisane zdanie łączące sprawę z celem; pomocniczo nazwa projektu.
2. **Na czym skończyłem?** Ostatni zapis z datą, bez wymagania czytania całej historii.
3. **Pierwszy ruch.** Zapisany następny krok albo jawny brak; bez tworzenia nowego zobowiązania.
4. **Materiały.** Istniejące odnośniki lub informacja o ich braku.

Nazwa działania identyfikuje kartę. Status zawieszenia i niezgodność kontekstu muszą być widoczne, gdy występują. Szczegółowe identyfikatory i historia nie muszą zajmować głównego widoku — to wariant do oceny i ewentualnej rewizji wymagań.

Poza pierwszą próbą: procenty postępu, nagrody, automatyczne przetwarzanie całego inboxu, generowanie pełnego planu, zmiana terminu, obsługa spraw i automatyczne wznowienie celu. Nie usuwamy ich potrzeb z roadmapy; ten fragment sprawdza N05/H03.

### Przykład syntetyczny — pełne dane

> **Porównanie kopii zapasowej laptopa**
>
> **Po co:** chcę móc odzyskać ważne pliki po awarii laptopa.
> Projekt: uruchomienie kopii zapasowej.
>
> **Na czym skończyłem:** porównałem ceny. Nie sprawdziłem jeszcze odzyskiwania danych w opcji B. Zapis z 8 września.
>
> **Pierwszy ruch:** otwórz porównanie i sprawdź procedurę odzyskiwania danych w opcji B.
>
> **Materiały:** zapisane porównanie.

Treść jest ilustracją, nie notatką użytkownika. Ta makieta świadomie nie pokazuje numeru wersji ani pełnego adresu. Nie stanowi realizacji wszystkich wymagań 0.1; rozbieżności są wskazane powyżej.

### Ten sam przykład — zapis lakoniczny

Jeśli wiadomo tylko „backup laptopa”, uczciwa karta na dziś ma brak sensu, stanu i kroku. Rozbudowanie jej na podstawie domysłów ukrywałoby problem.

> **Backup laptopa**
>
> Nie ma zapisanego kontekstu ani następnego kroku.
> Do ustalenia: co chciałeś mieć gotowe na końcu tej sprawy?

Pytanie zadaje prowadzący próby, nie zaimplementowany program. Jeśli takie braki dominują w rzeczywistych notatkach, H03 może potrzebować wcześniejszego opracowania jednej notatki z H02. To zależność do zbadania; nie powód, żeby wymagać pełnego planowania od użytkownika.

## Plan bieżącego fragmentu i dowody

| Zadanie | Stan | Dowód lub brak |
| --- | --- | --- |
| Zapisać roadmapę R1–R7 i osobny tor poprawności | Wykonane | ROADMAP.md. |
| Przejrzeć 7 wymagań i powiązane przykłady | Wykonane — przegląd dokumentów | Ustalenia powyżej, w tym luka pustej notatki. |
| Przygotować minimalną kartę i wariant brakujących danych | Wykonane — propozycja | M1 powyżej; nie jest wynikiem badania. |
| Otrzymać jedną rzeczywistą notatkę | Oczekuje na dane użytkownika | Zadano jedno krótkie pytanie; odpowiedzi jeszcze nie zapisano. |
| Przejść jej treść z użytkownikiem i ustalić minimalny wariant | Oczekuje | Nie symulujemy wypowiedzi ani akceptacji użytkownika. |
| Zaktualizować wymagania i scenariusze po przeglądzie | Do wykonania | Zachować ID; zwiększyć rewizję zmienionych wymagań, dopisać brakujące AC/TC i odświeżyć macierz. |
| Przeprowadzić R2 według protokołu UX | not_run | Potrzebna obserwacja; odróżnić demonstrację od próby bez podpowiedzi. |

R1 nie jest jeszcze zakończony: gotowa jest część analityczna i konkretny materiał do rozmowy. Po odpowiedzi użytkownika przygotować kartę tylko z podanych faktów i zadać najwyżej jedno niezbędne pytanie o brakujący kontekst. Nie żądać całego celu, projektu i DoD naraz.
