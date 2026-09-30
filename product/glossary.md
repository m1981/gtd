# Słownik pojęć i zasady jednoznacznego języka

Data: 2026-09-30. Wersja: 0.1. Status: robocze definicje do stosowania przy opracowywaniu wymagań. Podstawa: [zakres produktu](use-cases/00-scope.md) i [propozycja pierwszego produktu](first-product.md). Słownik nie oznacza zatwierdzenia wszystkich funkcji ani rozpoczęcia implementacji.

Dokument ustala znaczenia na potrzeby tego produktu. Nie jest uniwersalnym słownikiem GTD ani nowym modelem danych. Polskich nazw używamy w wymaganiach i rozmowie, angielskich odpowiedników w kodzie oraz testach. Wskazane terminy nie przesądzają nazw tabel, klas ani zestawu statusów.

## Sprawy i ich znaczenie

| Pojęcie | Termin angielski | Znaczenie w produkcie i granica |
| --- | --- | --- |
| Sprawa | matter | Ogólne określenie czegoś, czym użytkownik się zajmuje lub co rozważa. Może okazać się działaniem, projektem albo materiałem. Nie oznacza zobowiązania ani osobnego typu rekordu. |
| Wpis | captured item | Utrwalona notatka przechwycona przez użytkownika. Ma tożsamość i oryginalną treść; może jeszcze nie mieć określonego znaczenia. |
| Oryginalna treść | original text | Treść z chwili przechwycenia, zachowana jako źródło. Późniejszy opis nie zastępuje jej w historii. |
| Inbox | inbox | Zbiór wpisów, których opracowanie nie zostało zakończone. Nie jest listą rzeczy obiecanych do wykonania. |
| Przechwycenie | capture | Zapisanie myśli bez wymagania decyzji o jej znaczeniu, projekcie lub terminie. |
| Opracowanie wpisu | clarification | Ustalenie znaczenia wpisu i sposobu dalszego postępowania. Obejmuje doprecyzowanie, decyzję użytkownika oraz uporządkowanie zapisu; można je przerwać. |
| Doprecyzowanie | elaboration | Uzupełnienie informacji potrzebnych do zrozumienia sprawy, np. odpowiedź na pytanie o intencję. Samo w sobie nie oznacza przyjęcia działania. |
| Działanie | action | Konkretna czynność, którą użytkownik zdecydował się wykonać. Może istnieć bez projektu. Ogólny zamiar wymagający kilku czynności nie staje się pojedynczym działaniem tylko przez zapis w jednym wierszu. |
| Następne działanie | next action | Działanie możliwe do rozpoczęcia przy dostępnych warunkach i zasobach, bez wcześniejszego wykonania innego znanego kroku. Nie oznacza obowiązku wykonania go teraz. |
| Pierwszy krok rozpoczęcia | starting step | Krótka wskazówka, jak zacząć wybrane działanie, np. otworzyć zapisany cennik. Nie tworzy automatycznie kolejnego zadania ani hierarchii podzadań. |
| Projekt | project | Zamierzony rezultat wymagający więcej niż jednego działania. Ma opis oczekiwanego rezultatu; może istnieć bez formalnego celu i z jeszcze nieustalonym następnym działaniem. |
| Oczekiwany rezultat projektu | project outcome | Opis stanu, który użytkownik chce uzyskać i po którym rozpozna zakończenie projektu. Nie jest listą czynności. |
| Kryterium ukończenia | completion criterion | Warunek pozwalający rozpoznać ukończenie danego działania lub osiągnięcie rezultatu projektu. Może być zawarty w opisie; nie wymaga osobnego formularza DoD. |
| Cel | goal | Pożądana zmiana lub korzyść, której mogą służyć projekty i działania. Powiązanie z formalnie zapisanym celem jest opcjonalne. |
| Uzasadnienie | purpose | Odpowiedź „po co mi ta sprawa?”. Może być krótkim zdaniem, bez tworzenia obiektu celu. |
| Zobowiązanie | commitment | Jawna decyzja użytkownika, że podejmuje się działania lub projektu. Sam pomysł, zapis, termin zasugerowany przez AI albo przeczytanie karty nie stanowią takiej decyzji. Termin nie jest obowiązkowy. |
| Oczekiwanie | waiting for | Zapis tego, na jaki wynik, zdarzenie lub czyją odpowiedź użytkownik czeka. Czekanie i ewentualne działanie przypominające to różne rzeczy. |
| Kiedyś/może | someday maybe | Sprawa zachowana do przyszłego rozważenia, bez bieżącej decyzji o realizacji. Nie oznacza obietnicy wykonania w późniejszym terminie. |
| Materiał | reference material | Informacja lub odnośnik zachowany do wykorzystania. Sam w sobie nie wymaga wykonania. Załączniki binarne pozostają poza pierwszym zakresem. |

„Zadanie” jest dopuszczalne w swobodnej rozmowie, ale w wymaganiach zastępujemy je dokładnym pojęciem: wpis, działanie albo projekt. „Pozycja” zawsze wymaga wskazania zbioru, np. pozycja przeglądu. Kategorie opracowania nie są jedną wyłączną klasyfikacją wszystkich danych: projekt może mieć materiały i oczekiwanie, a wpis może dać początek projektowi oraz jego działaniu. Reguły takich powiązań określą przypadki użycia.

## Wiedza, propozycje i decyzje

| Pojęcie | Termin angielski | Znaczenie w produkcie i granica |
| --- | --- | --- |
| Informacja podana przez użytkownika | user supplied information | Zapis tego, co użytkownik przekazał. System zna źródło, ale nie uznaje tej informacji za niezależnie zweryfikowaną prawdę. |
| Brak informacji | unknown | Wartość nie została ustalona. Nie jest zerem, odpowiedzią „nie”, pustym budżetem ani zgodą na domysł. |
| Propozycja | proposal | Treść lub zmiana przedstawiona do rozważenia, ze wskazaniem pochodzenia. Do zatwierdzenia nie jest przyjętym działaniem ani zmianą zamiaru użytkownika. |
| Szkic opracowania | clarification draft | Zachowany postęp doprecyzowania przed końcową decyzją. Trwałe zapisanie szkicu nie oznacza zatwierdzenia zawartych w nim propozycji. |
| Decyzja użytkownika | user decision | Jawny wybór dotyczący określonej sprawy i określonej zmiany. Zawsze nazywamy przedmiot decyzji, np. przyjęcie działania lub rezygnację z projektu. |
| Zatwierdzenie propozycji | proposal acceptance | Decyzja o przyjęciu wskazanej treści lub zmiany. Zatwierdzenie poprawionej nazwy nie jest automatycznie zgodą na wszystkie inne propozycje. |
| Rozstrzygnięcie | decision resolution | W dokumentacji używamy tylko z dopełnieniem: rozstrzygnięcie konkretnego pytania lub propozycji przez zapisaną decyzję. Nie oznacza wykonania pracy ani osobnej kolejki decyzji. |
| Kontekst powrotu | resumption context | Dostępne uzasadnienie, zapis miejsca przerwania, następne działanie, pierwszy krok i materiały pomagające wrócić do sprawy. Braki są widoczne. |
| Karta powrotu | resume card | Sposób przedstawienia kontekstu powrotu. Odczyt karty nie tworzy zobowiązania i nie zmienia stanu pracy. |
| Notatka z pracy | work note | Zapis wykonanych czynności, wyniku lub miejsca przerwania. Nie jest samoczynnie deklaracją ukończenia. |

Nie używamy samego „zaakceptowane” bez podania, co zaakceptowano. Potwierdzenie „rozumiem ten opis” oznacza ocenę zrozumiałości, nie decyzję „wykonam to działanie”.

## Wykonanie i czas

| Pojęcie | Termin angielski | Znaczenie w produkcie i granica |
| --- | --- | --- |
| Praca nad działaniem | work on an action | Podejmowanie czynności, również bez doprowadzenia działania do końca. |
| Wynik pracy | work result | To, co powstało lub czego dowiedziano się podczas pracy; może ujawnić przeszkodę albo potrzebę dalszego kroku. |
| Ukończenie działania | action completion | Deklaracja użytkownika, że czynność została wykonana zgodnie z jej znaczeniem i kryterium ukończenia. System zapisuje deklarację i jej czas; nie potwierdza niezależnie zdarzenia w świecie. |
| Osiągnięcie rezultatu projektu | project outcome achievement | Deklaracja użytkownika, że uzyskano oczekiwany rezultat. Ukończenie ostatniego znanego działania samo tego nie dowodzi. |
| Zamknięcie projektu | project closure | Jawne zakończenie prowadzenia projektu ze wskazaniem, czy rezultat osiągnięto, czy zrezygnowano. Rezygnacja nie jest sukcesem projektu. |
| Rezygnacja | abandonment | Decyzja, że użytkownik nie będzie dalej realizował przyjętego działania lub projektu. Nie oznacza ukończenia ani usunięcia historii. |
| Odrzucenie wpisu | discard | Decyzja, że z przechwyconego wpisu nie wynika nic do dalszego prowadzenia lub zachowania jako materiał. Nie utożsamiamy jej z trwałym usunięciem danych. |
| Rzeczywisty termin | due date | Podana przez użytkownika granica czasu, do której coś ma zostać wykonane lub dostarczone. Nie jest datą zapisu, życzeniem „może jutro” ani prognozą systemu. |
| Sprawa po terminie | overdue matter | Niewykonane zobowiązanie, którego rzeczywisty termin minął. Sam wiek wpisu lub nieprzejrzenie sprawy nie spełniają tej definicji. |
| Zaległość | overdue commitment | W tym produkcie synonim niewykonanego zobowiązania po rzeczywistym terminie. W wymaganiach preferujemy „sprawa po terminie”, żeby nie obejmować tym słowem całego inboxu. |

Nie używamy samodzielnego „odłóż”. Nazywamy konkretny zamiar: przerwij opracowanie, pomiń w tej sesji, przenieś do kiedyś/może albo zmień termin. Każdy ma inne skutki; przerwanie lub pominięcie nie przesuwają rzeczywistego terminu. Szczegółowa interpretacja terminów z samą datą i stref czasowych wymaga osobnej reguły przed implementacją.

## Przegląd

| Pojęcie | Termin angielski | Znaczenie w produkcie i granica |
| --- | --- | --- |
| Przegląd GTD | GTD review | Sprawdzenie aktualności i kompletności własnych spraw w ustalonym zakresie kategorii. Może prowadzić do aktualizacji decyzji; nie wymaga wykonania wszystkich działań. |
| Zakres przeglądu | review scope | Kategorie i sprawy objęte danym przeglądem. Pełny zakres pierwszego produktu obejmuje inbox, terminy, projekty i działania, oczekiwanie oraz kiedyś/może. |
| Sesja przeglądu | review session | Odcinek pracy użytkownika nad przeglądem. Przegląd może obejmować kilka sesji; koniec sesji nie dowodzi ukończenia przeglądu. |
| Porcja przeglądu | review batch | Podzbiór spraw przedstawiony do obsługi w danym odcinku. Ogranicza bieżącą ilość pracy, nie usuwa pozostałych spraw z zakresu. |
| Sprawa przejrzana | reviewed matter | Użytkownik świadomie ocenił jej aktualny zapis i potwierdził lub zmienił sposób dalszego postępowania. Samo wyświetlenie nie wystarcza; nowa decyzja nie zawsze jest potrzebna. |
| Sprawa pominięta | skipped matter | Użytkownik przeszedł dalej bez zakończenia oceny. Pozostaje do przejrzenia, zachowuje dotychczasowe zobowiązania i terminy. |
| Miejsce przerwania przeglądu | review checkpoint | Zapis umożliwiający wznowienie: zakres oraz informacja, co przejrzano, pominięto i co pozostało. Nie jest postępem wykonania projektów. |
| Ukończenie przeglądu | review completion | Wszystkie sprawy należące do jego zakresu zostały przejrzane. Ukończenie porcji lub przerwanie sesji nie spełniają tego warunku dla szerszego zakresu. |

Sposób włączania nowych oraz zmienionych spraw do trwającego przeglądu pozostaje do ustalenia w przypadku użycia. Słownik nie rozstrzyga, czy zakres będzie utrwalonym zbiorem czy zbiorem aktualizowanym. System nie może deklarować pełnego, aktualnego przeglądu, jeśli nie sprawdził objętych nim zmian.

## Język przypadków użycia i testów

Poniższe znaczenia stosujemy lokalnie podczas opracowywania przypadków użycia w podejściu wskazanym w [dokumencie zakresu](use-cases/00-scope.md).

| Pojęcie | Termin angielski | Znaczenie |
| --- | --- | --- |
| Aktor | actor | Rola podmiotu poza granicą systemu, który z nim współdziała. Użytkownik jest aktorem głównym, opcjonalna zewnętrzna usługa AI wspierającym; baza danych nie jest aktorem. |
| Cel aktora | actor goal | Wynik, który aktor chce uzyskać przez użycie systemu, np. zachować myśl. To inne znaczenie niż osobisty cel przechowywany przez produkt. |
| Przypadek użycia | use case | Opis interakcji aktora z systemem prowadzących do celu, wraz z istotnymi wariantami. Nie jest ekranem ani pojedynczym testem. |
| Wyzwalacz | trigger | Zdarzenie rozpoczynające przypadek użycia. |
| Warunek wstępny | precondition | Stan zakładany przed rozpoczęciem opisywanego przebiegu. Nie zastępuje opisu obsługi błędów. |
| Gwarancja minimalna | minimal guarantee | To, co system zapewnia także wtedy, gdy cel nie został osiągnięty, np. zachowanie wcześniej zapisanych odpowiedzi. |
| Gwarancja sukcesu | success guarantee | Obserwowalny stan po osiągnięciu celu przypadku użycia. Nie jest ogólną obietnicą korzyści życiowej. |
| Scenariusz główny | main success scenario | Typowy przebieg zakończony osiągnięciem celu aktora. |
| Rozszerzenie | extension | Warunek i dalszy przebieg odbiegający od scenariusza głównego, np. przerwanie lub niedostępność AI. |
| Kryterium akceptacji | acceptance criterion | Sprawdzalny warunek poprawnego zachowania produktu. Nie należy go mylić z kryterium ukończenia osobistego działania. |
| Weryfikacja | verification | Sprawdzenie, czy produkt spełnia określone wymagania. |
| Walidacja użytkowa | usability validation | Sprawdzenie z użytkownikiem, czy zachowanie produktu pomaga mu w rzeczywistym użyciu. Przechodzący test techniczny tego nie dowodzi. |

## Reguły pisania wymagań

1. Jedno pojęcie ma jedno znaczenie w danym zdaniu. Używamy nazw ze słownika; nie zastępujemy „działania” słowami „wpis” lub „projekt” dla stylistycznej różnorodności.
2. Piszemy, kto robi co i na jakim obiekcie: „Użytkownik zatwierdza propozycję działania”, następnie „System zapisuje przyjęte działanie”. Unikamy „sprawa zostaje obsłużona”.
3. Rozdzielamy zapis danych, decyzję, pracę w świecie i deklarację ukończenia. Trwałe zapisanie odpowiedzi nie oznacza przyjęcia propozycji; przyjęcie nie oznacza wykonania.
4. Wymaganie nazywa warunek, zachowanie i obserwowalny wynik. „Łatwo”, „inteligentnie”, „automatycznie” i „szybko” bez warunków lub miary nie są kryteriami testowymi. Cele dotyczące wysiłku poznawczego sprawdzamy również z użytkownikiem.
5. „Musi” oznacza wymagane zachowanie w opisanych warunkach, „może” możliwość. Nie używamy „powinien” do ukrywania nierozstrzygniętej decyzji; oznaczamy ją jako „do ustalenia”.
6. „Zapisano” oznacza potwierdzony trwały zapis, możliwy do odczytania po ponownym uruchomieniu. Samo wyświetlenie tekstu w formularzu nie spełnia tej deklaracji. Granice odporności na awarie trzeba określić oddzielnie.
7. Brak, zero, odmowa, pominięcie i nieaktualność to różne informacje. Nie zastępujemy ich jedną pustą wartością w wymaganiach.
8. „Zakończ”, „zaakceptuj”, „wróć”, „odłóż” i „usuń” wymagają wskazania przedmiotu oraz skutku. Odrzucenie wpisu i trwałe usunięcie danych nie są synonimami.
9. „Postęp” wymaga dopowiedzenia: w opracowaniu, przeglądzie, wykonaniu działań lub osiąganiu rezultatu. Liczba odhaczeń nie jest automatycznie procentem osiągnięcia celu.
10. Nazwy i definicje nie wprowadzają funkcji poza zakresem SC. Terminy Q/T, ADMIN, kolejka naruszeń i pakiet naprawczy zachowują historyczne znaczenie wyłącznie w `experiment/`.

## Przykłady rozstrzygające niejednoznaczności

| Nieprecyzyjne zdanie | Jednoznaczny zapis |
| --- | --- |
| Mam 40 zaległości. | Mam 40 nieopracowanych wpisów w inboxie. O liczbie spraw po terminie ten fakt nic nie mówi. |
| Zadanie Harry Potter. | Wpis „Harry Potter Wotford” dotyczy pomysłu zbierania pieniędzy na wyjazd. Budżet jest nieznany; do oszacowania przyjęto 6 dzieci i 4 dorosłych. |
| Użytkownik zaakceptował kartę, więc dodaj zadanie. | Użytkownik potwierdził, że rozumie kartę. Przyjęcie proponowanego działania wymaga osobnej, jednoznacznej decyzji. |
| Projekt wykonany, bo sprawdziłem ceny. | Użytkownik ukończył działanie sprawdzenia cen. Osiągnięcie rezultatu projektu wymaga oceny tego rezultatu. |
| Przegląd skończony po pięciu sprawach. | Sesja zakończona; pięć spraw przejrzano. Pozostałe i pominięte sprawy nadal należą do nieukończonego zakresu przeglądu. |
| Zapisz brak budżetu jako 0. | Zachowaj informację, że budżetu nie ustalono. Kwota 0 oznaczałaby znaną wartość i zmieniałaby sens danych. |

## Utrzymanie słownika

Przy nowym przypadku użycia najpierw wykorzystujemy istniejące pojęcia. Nowe dodajemy tylko wtedy, gdy opisują odrębne znaczenie potrzebne użytkownikowi lub jednoznacznym wymaganiom. Zmianę znaczenia trzeba uwzględnić w odwołujących się wymaganiach i testach; archiwum eksperymentów pozostaje historyczne. Nie tworzymy osobnego mechanizmu ani encji dla każdego wiersza słownika.
