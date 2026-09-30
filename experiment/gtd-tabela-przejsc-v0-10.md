# GTD — tabela przejść v0.10

Data: 2026-09-15. Rozszerzenie [v0.9](gtd-tabela-przejsc-v0-9.md), zgodne z zachowaniem historii i kosztem jednej jednostki ADMIN na sprawę z [U1–U7](gtd-ustalenia-v1-2026-09-15.md).

## Zakres i jawne założenia próby

Jedna propozycja obejmuje otwartą sprawę globalną i jedną otwartą sprawę celu. Użytkownik deklaruje pełną odpowiedź na obie, potwierdza przywrócenie pojemności i wybiera dla celu kontynuację, zawieszenie, porzucenie albo osiągnięcie. Wznowienie zawieszonego celu jest wariantem kontynuacji. Nie wymaga ponownego zawieszenia tylko po to, żeby naprawić globalny konflikt.

Koszt wynosi dwa rzeczywiste, odrębne sloty ADMIN: jeden za sprawę globalną, drugi za sprawę celu. Model rozkłada obsługę jednego pakietu na przygotowanie i zakończenie. Zakończenie używa identyfikatora zapisanej propozycji; nie wymaga ponownego wpisania odpowiedzi. Do tego momentu żadna z dwóch spraw nie jest rozstrzygnięta. Przygotowanie nie daje częściowego zamknięcia ani kredytu do dowolnej późniejszej sprawy.

**Protokół dwóch etapów, utrata kosztu przerwanej lub nieudanej próby oraz sposób potwierdzania naprawionej pojemności są założeniami wykonanej próby. Nie dopisujemy ich jako osobno zatwierdzonej polityki produktu.** Potwierdzenie pojemności jest symboliczną deklaracją. Sprawdzany wariant przywraca dostępność całego istniejącego planu i zamienia BUFFER na ADMIN, jak wcześniejsza odpowiedź globalna; nie tworzy czasu poza planem i nie zwiększa Q.

## Przejścia

| Operacja | Warunki | Koszt | Wynik |
| --- | --- | --- | --- |
| Przygotuj pakiet (`prepare_repair`) | Dostępny ADMIN, wybrana sprawa globalna, istniejąca sprawa celu, pełne pokrycie obu zestawów przyczyn, potwierdzenie pojemności, jeden z czterech wyników celu, brak innego przygotowanego pakietu. | 1 ADMIN. | Niezmienna propozycja i obraz istotnych danych. Cele, przydziały, plan i dostępność pozostają bez zmian. |
| Zakończ pakiet (`commit_repair`) | Późniejszy dostępny ADMIN, wybrana właściwa sprawa celu, aktualny identyfikator i zgodność danych z propozycją. | 1 ADMIN. | Na kopii sprawdź przywrócenie pojemności, pełną odpowiedź celu oraz wykonalność pozostałej kolejki. Dopiero poprawna całość zastępuje stan rzeczywisty. Obie sprawy zamykają się jednocześnie. |
| Niepoprawna lub niewykonalna odpowiedź końcowa | Brak wymaganych danych, trwała przeszkoda dla kontynuacji lub pozostały konflikt kolejki. | Próba w ADMIN zużywa slot. | Pakiet przerwany, bez częściowej zmiany zobowiązań lub pojemności. |
| Istotna zmiana danych | Zmiana sprawy/przyczyn, celu, jego przydziałów, zawieszenia/próby czekania, planu lub dostępności. | Samo unieważnienie bez ADMIN. | Przygotowany pakiet automatycznie przerwany; stara odpowiedź nie może rozstrzygnąć nowego stanu. |
| Przypomnienie | Zmienia wyłącznie datę przypomnienia. | Zgodnie z wcześniejszym modelem zdarzeń. | Pakiet zachowuje ważność; terminy przyczyn pozostają. |
| Anuluj (`cancel_repair`) | Istnieje przygotowany pakiet. | Bez dodatkowego ADMIN. | Pakiet przerwany; pierwszy koszt pozostaje w historii i nie przechodzi do następnej próby. |
| Brak odpowiedzi / brak dostępnego ADMIN | Brak możliwości faktycznej obsługi. | Brak płatności bez obsługi. | Brak zamknięcia. Czas i naruszenia biegną dalej; inne cele nadal mogą wykonywać pracę. |
| Powtórz zakończenie | Pakiet już zakończony lub przerwany. | Brak obsługi zamkniętej sprawy; próba na nadal otwartej sprawie w ADMIN zużywa slot. | Brak powtórnego skutku i ponownego przydziału z tego pakietu. |

## Sprawdzane własności i reprezentacja kosztu

Historia i stare terminy są niezmienne. Pakiet zachowuje zapis odpowiedzi i danych nawet po przerwaniu. Obie powiązane sprawy muszą zamknąć się w tej samej chwili; każda ma pokrycie wszystkich przyczyn. Wznowienie zachowuje tożsamość i wersję celu, a tworzy nowy przydział zgodnie z v0.7.

Dla zgodności ze starszym kontrolerem zamknięcia historii dodano wpis `administration` z `receipt=True`: przypisuje pierwszą płatność do chwili zamknięcia sprawy globalnej. To **potwierdzenie rozliczenia, nie trzeci slot**. Rzeczywisty koszt liczy się wyłącznie z wpisów bez `receipt`; nowe asercje wymagają dwóch rzeczywistych płatności w dwóch różnych chwilach i odwołania potwierdzenia do pierwszej płatności.

Strażnik wznowienia z v0.7 jest sprawdzany na pośrednim stanie prywatnej kopii po przywróceniu pojemności. To jawna zmiana semantyki względem osobnej operacji wznowienia: w rzeczywistym stanie wejściowym konflikt jeszcze istnieje. Dodatkowe asercje kontrolują rzeczywisty stan wejściowy, zgodność zapisanej propozycji i wykonalność wyniku. Pośredni stan nie jest publikowany jako wykonana część naprawy.

Nie ma ogólnej naprawy wielu celów, zmiany Q ani połączenia z edycją zakresu lub odnowieniem czekania. Przygotowanie nie blokuje normalnej pracy; jeśli praca zmieni dane celu, propozycja może stracić ważność. Model nie gwarantuje, że każdy pakiet da się ostatecznie wykonać, i nie prognozuje wszystkich przyszłych automatycznych spraw.
