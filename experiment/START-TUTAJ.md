# START TUTAJ — przekazanie projektu GTD
Data przygotowania: 2026-09-14.

## Mapa modelu do przeglądu — 2026-09-29

[Diagramy Mermaid obecnego modelu](architecture/model/README.md) pokazują całość,
stany celu, przydziały i kolejkę oraz brakujący pełny proces przeglądów GTD.
Legenda oddziela mechanizmy modeli od specyfikacji produktu i nowych propozycji.
Przeglądy nie są zastąpione przez kolejkę wyjątków. Sesje, porcje i wznawianie
przeglądu pozostają do doprecyzowania; nie wdrożono ich tym zapisem.

## Aktualny stan — szkic architektury karty, 2026-09-27

Przygotowano [struktury JSON i architekturę Mermaid](architecture/resume-card/README.md):
dane źródłowe, model widoku, odczyt przez port repozytorium i czysta projekcja.
Przykład pochodzi z rozmowy o wyjeździe: nieznany budżet, 6 dzieci i 4 dorosłych.
Proponowany następny krok pozostaje propozycją; cel i projekt nie są automatycznie tworzone.

Użytkownik potwierdził, że z przedstawionej karty wiedziałby, do czego wrócić.
To deklaracja zrozumiałości po rozmowie z pomocą, nie wynik powrotu po rzeczywistej
przerwie. Szczegóły i granice zapisano przy architekturze. Wcześniejszy zapis
oczekiwania na pierwszą notatkę jest historyczny.

Schemat jest propozycją techniczną; nie ma implementacji karty ani formalnego
walidatora JSON Schema. Rozszerzenia dotyczące pomysłu bez celu i pochodzenia kroku
wymagają jawnej aktualizacji wymagań przed implementacją. Kod i klucze JSON po angielsku.

## Historia — roadmapa realizacji i przegląd karty, 2026-09-15

Zapisano [roadmapę R1–R7](ROADMAP.md): przegląd → próba → wybór formatu →
implementacja → raport → pilotaż → kolejne fragmenty. Niezależna weryfikacja reguł
pozostaje osobnym torem. Nie rozpoczęto implementacji ani badań użytkowych.

Wykonano [analityczną część pierwszego zadania R1](requirements/resume-card/review.md):
przegląd 7 wymagań, minimalny wariant karty oraz przykład pełnych i brakujących danych.
Wskazano m.in. koszt pokazywania identyfikatorów oraz niejasną regułę pustej najnowszej
notatki. Dotychczasowe wymagania i scenariusze zachowano; propozycje zmian są jawne.

Użytkownik został poproszony o jedną rzeczywistą notatkę, bez jej porządkowania.
Przegląd z użytkownikiem oczekuje na ten materiał. Następnie ustalić minimalny wariant,
zaktualizować odpowiednie rewizje i scenariusze, przeprowadzić próbę R2 i ocenić format
traceability. Nie oznaczać przeglądu dokumentów jako testu programu lub badania UX.

## Historia — pierwszy przykład wymagań karty wznowienia, 2026-09-15

Przygotowano [N05 → H03 → wymagania → kryteria → scenariusze](requirements/resume-card/requirements.md):
7 wymagań w rewizji 1, 11 definicji scenariuszy, syntetyczne dane oraz plan badania
UX-RESUME-001. Jest to kompletny materiał do przeglądu formatu, ze statusem draft.
Karta służy odczytowi kontekstu; nie wznawia zawieszonego zobowiązania.

Nie ma implementacji karty ani kroków automatyzacji scenariuszy. Testy produktu
i badanie użytkowe mają status not_run. Macierz jest ręczna; format docelowy
traceability i generator raportu wybierzemy po przeglądzie tego przykładu.

Najbliższy krok: ocenić precyzję i użyteczność przykładu, a następnie porównać formaty
rejestru i mechanizmy automatycznego raportowania. Osobno pozostają próba karty
z użytkownikiem i niezależna weryfikacja kolejki. Nie zmieniono U1–U7 ani P1–P3.
Najnowszy model pozostaje v0.10. Kod i scenariusze pisz po angielsku.

## Historia — potrzeby użytkownika w kontekście ADHD, 2026-09-15

Zapisano [wstępne rozpoznanie doświadczeń i potrzeb](gtd-potrzeby-uzytkownika-adhd-v1.md),
zaakceptowane przez użytkownika jako trafny punkt wyjścia. Użytkownik potwierdził
pętlę unikania, trudność rozpoczęcia i pozostałe opisane trudności. Dokument rozdziela
relację użytkownika, interpretację przez pryzmat Barkleya i „ADHD 2.0” oraz hipotezy
funkcji do sprawdzenia. Nie jest diagnozą ani wynikiem testu użyteczności.

Najbliższy krok badawczy: powrót po gorszym tygodniu i opracowanie jednej lakonicznej
notatki. Badamy wysiłek rozpoczęcia, liczbę decyzji i odzyskanie kontekstu. Nie trzeba
czekać na aplikację ani wymagać od użytkownika uporządkowania całego inboxu.
Plan niezależnej weryfikacji reguł nadal obowiązuje jako osobny tor pracy.

Nowe rozpoznanie nie zmienia U1–U7 ani nie zatwierdza P1–P3. Najnowszym wykonanym
modelem pozostaje v0.10; nie wykonano nowych testów modelu ani próby z użytkownikiem.
Kod pisz po angielsku, dokumentację po polsku.

## Historia — przegląd polityki po v0.10, 2026-09-15

Wykonano [tabelę kosztów i operacji łączonych](gtd-polityka-administracji-v1.md):
reguły zatwierdzone, zachowanie modeli i konkretne rekomendacje P1–P3 są rozdzielone.
Sprawdzono ślady wyników v0.8–v0.10 oraz zgodność skrótów ich źródeł. Nie uruchamiano
ponownie modeli i nie ogłaszamy nowych wyników weryfikacji.

Istotna otwarta kwestia: v0.10 przenosi płatność do późniejszego zamknięcia sprawy.
Dwie jednostki kosztu nie rozstrzygają zgodności tego protokołu z zakazem częściowego
rozliczania w U6. Pozostaje eksperymentem, nie automatycznie przyjętą polityką v1.

Następny krok techniczny: [niezależna weryfikacja pojedynczych spraw i kolejki](gtd-plan-niezaleznej-weryfikacji-v1.md),
bez dziedziczenia obecnego silnika i bez zakładania akceptacji P1–P3. Plan jest gotowy;
narzędzie nie zostało jeszcze wybrane ani uruchomione. Etap 2 ma materiał decyzyjny,
ale polityka nie jest w pełni zatwierdzona. [ROADMAP.md](ROADMAP.md) wskazuje resztę prac.

Kod pisz po angielsku, dokumentację po polsku. Najnowszy wykonany model to nadal v0.10.

## Historia — wykonana iteracja v0.10, 2026-09-15

Wykonano pakiet naprawy globalnego konfliktu pojemności i sprawy celu. Dwa
rzeczywiste sloty ADMIN opłacają dwie sprawy; obie zamykają się razem. Przygotowanie
nie zmienia zobowiązań, a nieaktualny albo niewykonalny pakiet jest przerywany.
Protokół oraz koszt przerwanej próby pozostają jawnymi założeniami modelu.

- [Uruchomienie v0.10](README-v0-10.md), kod: `check_model_v0_10.py`.
- [Tabela v0.10](gtd-tabela-przejsc-v0-10.md), [raport v0.10](gtd-raport-weryfikacji-v0-10.md), wyniki: `results-v0-10.json`.
- Przeszło 121 nowych scenariuszy, 620 regresji, 405 przebiegów drzewa
  (1815 kroków) i 5 przypadków granicznych; wykryto 5 mutacji.
- Odtworzony pełny wynik v0.9 jest identyczny; starsze źródła i wyniki zachowano.

Wskazany wtedy przegląd polityki wykonano w dokumencie powyżej, wraz z propozycją
ograniczenia pierwszego rdzenia i planem niezależnej weryfikacji. Nowe rekomendacje
nie mają statusu zatwierdzonych U1–U7. [ROADMAP.md](ROADMAP.md) opisuje pozostałe etapy. Rdzeń, trwały zapis,
interfejs i pilotaż nadal są przed nami. Nie ma pełnego dowodu ani wyniku TLC.

Kod pisz po angielsku, dokumentację po polsku.

## Historia — wykonana iteracja v0.9, 2026-09-15

Wykonano ograniczone odnowienie blokady: jawna podstawa, reakcja, warunek wyjścia
i koniec próby, bez zerowania całego oczekiwania, D i dat postępu. Odnowienie jest
wariantem „Kontynuuję” i pozostawia cel zablokowany. Nie naprawia automatycznie
globalnego konfliktu ani nie wykonuje zaległej pracy.

- [Uruchomienie v0.9](README-v0-9.md), kod: `check_model_v0_9.py`.
- [Tabela v0.9](gtd-tabela-przejsc-v0-9.md), [raport v0.9](gtd-raport-weryfikacji-v0-9.md), wyniki: `results-v0-9.json`.
- Przeszło 165 nowych scenariuszy, 455 scenariuszy regresji na nowym modelu,
  416 przebiegów drzewa i 3 przypadki graniczne; wykryto 6 mutacji.
- Ukończone materiały do v0.8 zapisano przed tą iteracją w commicie `4d79898`.

Wskazaną wtedy naprawę konfliktu pojemności powiązanego ze sprawą celu wykonano
w ograniczonym modelu v0.10, z jawnym kosztem i zachowaniem terminów.
Aktualne dalsze etapy są w [ROADMAP.md](ROADMAP.md). Nadal potrzebne są parametry
docelowe, niezależna weryfikacja, a potem rdzeń, zapis, interfejs i pilotaż.
Nie jest to pełny dowód procesu ani gotowa aplikacja.

Kod pisz po angielsku, dokumentację po polsku. Wcześniejsze źródła i wyniki są
zachowane, a nowe moduły korzystają z nich jako zależności.

## Historia — wykonana iteracja v0.8, 2026-09-15

Wykonano zmianę zakresu i wersji kryterium, także przy zaległości, blokadzie
i zawieszeniu. Raport sukcesów przypisuje dowód tylko do właściwej wersji.
Edycja nie usuwa historii i sama nie zamyka sprawy. Protokół edycji i jego koszt
są jawnie opisanym wariantem próby, nie dodatkową akceptacją polityki produktu.

- [Uruchomienie v0.8](README-v0-8.md), kod: `check_model_v0_8.py`.
- [Tabela v0.8](gtd-tabela-przejsc-v0-8.md), [raport v0.8](gtd-raport-weryfikacji-v0-8.md), wyniki: `results-v0-8.json`.
- Przeszły 143 nowe scenariusze, 312 scenariuszy regresji na nowym modelu,
  2425 przebiegów drzewa edycji/odpowiedzi i 3 przypadki graniczne. Wykryto
  6 mutacji. Nie jest to pełny graf ani niezależny dowód.

Pełny stan prac i pozostałe etapy są w [ROADMAP.md](ROADMAP.md).
Wskazane wówczas ograniczone odnowienie blokady wykonano w v0.9 z zachowaniem
całego czasu oczekiwania, historii postępu i naruszeń. Rdzeń aplikacji, trwały
zapis, interfejs i pilotaż nadal są przed nami; bramka do produktu nie jest spełniona.

Kod pisz po angielsku, dokumentację po polsku. Wcześniejsze źródła i wyniki
zachowano; nowy model korzysta z ich niezmienionych modułów.

## Historia — wykonana iteracja v0.7, 2026-09-15

Wykonano zawieszenie → przegląd → wznowienie tego samego celu. Model zachowuje
historię i stare przydziały, otwiera terminowy przegląd i sprawdza pojemność przed
utworzeniem nowego przydziału. Brak odpowiedzi nie zmienia samoczynnie statusu.

- [Uruchomienie v0.7](README-v0-7.md), kod: `check_model_v0_7.py`.
- [Tabela v0.7](gtd-tabela-przejsc-v0-7.md), [raport v0.7](gtd-raport-weryfikacji-v0-7.md), wyniki: `results-v0-7.json`.
- Przeszły 143 nowe scenariusze, 169 scenariuszy regresji v0.6 na nowym modelu,
  125 przebiegów drzewa odpowiedzi i 4 przypadki graniczne historii; wykryto
  5 mutacji. To ograniczone sprawdzenia, nie pełny graf ani wynik TLC.

Wskazany wówczas następny krok — zmianę zakresu i wersji kryterium, również przy
zaległości i zawieszeniu — wykonano w v0.8 z ochroną historii sukcesu W8. Raport opisuje także
koszt naprawy globalnego konfliktu przed wznowieniem i pozostałe ograniczenia.
Rdzeń produktu, trwały zapis, interfejs i pilotaż pozostają nierozpoczęte;
bramka do implementacji produktu nadal nie jest spełniona.

Kod pisz po angielsku, dokumentację po polsku. Wcześniejsze modele i wyniki są
historyczne i zachowane; nowy model korzysta z ich niezmienionych modułów.

## Historia — wykonana iteracja v0.6, 2026-09-15

Wykonano dostosowanie wspólnego modelu do zatwierdzonych U1–U7: grupowanie
przyczyn, odpowiedź w jednym slocie ADMIN, cztery wyniki decyzji i możliwość
wyboru późniejszej sprawy bez usuwania wcześniejszych terminów i naruszeń.

- [Uruchomienie v0.6](README-v0-6.md), kod: `check_model_v0_6.py`.
- [Tabela v0.6](gtd-tabela-przejsc-v0-6.md): wykonywalne reguły i jawne założenia.
- [Raport v0.6](gtd-raport-weryfikacji-v0-6.md), wyniki: `results-v0-6.json`.
- Przeszło 169 scenariuszy, 1545 przebiegów prefiksowych, 1523 przebiegi wyborów
  odpowiedzi i sprawdzenia planera/granic; wykryto 10 mutacji. Są to ograniczone
  sprawdzenia, nie pełny graf wspólnego modelu ani dowód dla 336 slotów.

Zakres i U1–U7 są zatwierdzone; wspólny model został zaktualizowany i sprawdzony
w zakresie raportu. Rdzeń aplikacji, trwały zapis, interfejs i pilotaż pozostają
nierozpoczęte. Bramka do implementacji produktu nadal nie jest spełniona.
Wskazany wtedy następny krok — zawieszenie → przegląd → wznowienie tego samego
celu — wykonano w v0.7 opisanej powyżej. Pozostałe ograniczenia
oraz potrzebę niezależnej weryfikacji opisuje raport.

Kod pisz po angielsku, dokumentację po polsku. Historyczne pliki v0.4/v0.5
i ich wyniki zachowano; v0.6 korzysta z wcześniejszych modułów jako zależności.

## Zatwierdzone zasady — dwie akceptacje z 2026-09-15

Użytkownik zatwierdził uproszczone zasady zaległości, wykonania i rozstrzygania
decyzji. Obowiązujący zapis znajduje się w
[ustaleniach v1 z 2026-09-15](gtd-ustalenia-v1-2026-09-15.md).
Przeczytaj go po kontrakcie W1–W8, przed interpretowaniem roboczych założeń v0.5.

Zatwierdzono: jeden otwarty przydział i najwyżej jedną otwartą sprawę na cel,
brak narastania Q za minione cykle, pracę z wynikiem oddzieloną od postępu
i sukcesu, cztery wyniki decyzji, łączenie przyczyn bez przesuwania wcześniejszego
terminu, jeden stały slot administracyjny na rozstrzygnięcie oraz osobną sprawę
globalnego konfliktu pojemności. Szczegółowy zakres akceptacji i pozostałe
niewiadome są w powyższym dokumencie; nie zatwierdzono zbiorczo całych D1–D5.

W drugiej akceptacji tego samego dnia zatwierdzono U7: kolejność według terminów
jest zaleceniem, użytkownik może obsłużyć inną sprawę. Pominięcie i przypomnienie
nie zmieniają terminu ani nie zamykają sprawy. Blokowane są tylko działania
zależne od nierozstrzygniętej decyzji; globalny konflikt pojemności nadal blokuje
nowe zobowiązania. Zaległości pozostają widoczne i wracają w przeglądzie.

Model i wyniki v0.5 opisują wcześniejszą semantykę: osobne sprawy dla
poszczególnych przyczyn, częściowo rozliczany koszt 1/2 i obowiązkową obsługę
pierwszej sprawy EDF. Sama akceptacja nie była wynikiem nowej weryfikacji.
Późniejsze wykonanie v0.6 i jego ograniczony zakres opisano powyżej.

## Historia — wykonana iteracja v0.5 z 2026-09-14

Wykonano wspólny model i ograniczone sprawdzenia opisane w `README-v0-5.md`,
`gtd-tabela-przejsc-v0-5.md` oraz `gtd-raport-weryfikacji-v0-5.md`.
Kod: `check_integrated_model.py`; wyniki: `results-v0-5.json`.
Baza została odtworzona w `results-reproduced.json` i porównana bez rozbieżności.
Kod nowej iteracji jest po angielsku, dokumentacja po polsku.

Przeszło 50 scenariuszy, 1535 prefiksowych przebiegów oraz dodatkowe sprawdzenia
integracji planera; wykryto 7 nowych mutacji. Nie jest to pełne przeszukanie
wspólnego grafu. TLC nie uruchomiono: brak lokalnego środowiska Java.
Bramka do implementacji produktu pozostała otwarta. Wskazany wówczas następny krok
dotyczył rozstrzygnięcia polityki zaległości i powiązanych decyzji; aktualizacja
z 2026-09-15 powyżej opisuje późniejszą akceptację i dalszą pracę.

Poniższa treść i `PROMPT-DO-NOWEJ-SESJI.txt` dokumentują wejście do już wykonanej
iteracji v0.5. Nie należy ponownie traktować ich jako niewykonanego zlecenia.

## Cel przekazania
Kontynuacja modelowania i systematycznej weryfikacji jednoosobowego narzędzia GTD z celami. Użytkownik zaakceptował zakres produktu v1. Nie budujemy jeszcze aplikacji; bieżącym zadaniem jest połączenie dotychczasowego planera ze stanami celów i kolejką decyzji.

Do nowej sesji wystarczy załączyć ten ZIP i wkleić PROMPT-DO-NOWEJ-SESJI.txt. Jeżeli sesja nie potrafi rozpakować ZIP, należy załączyć wszystkie dziewięć plików z archiwum.

## Zawartość i kolejność czytania
1. START-TUTAJ.md — aktualny etap, status i kolejność pracy.
2. gtd-kontrakt-wlasnosci-v0-2.md — utrwalone streszczenie wymaganych własności W1–W8.
3. gtd-karta-decyzji-v1.md — zaakceptowany zakres i pięć roboczych rekomendacji.
4. gtd-tabela-przejsc-v0-4.md — aktualna specyfikacja procesu i deklarowany zakres sprawdzenia.
5. README.md — uruchomienie bazowego modelu.
6. check_model.py — rzeczywiście wykonany kod modelu i eksploratora.
7. results.json — zachowany wynik bazowy.
8. gtd-raport-weryfikacji-v0-4.md — interpretacja, kontrprzykłady i ograniczenia.
9. PROMPT-DO-NOWEJ-SESJI.txt — treść zlecenia dla następnej sesji.

## Co jest uzgodnione, a co robocze
Zakres zatwierdzony: jedna osoba; cele, projekty i następne działania; dostępność i zobowiązania; plan pracy; wykonanie, wyniki i blokady; rozstrzyganie konfliktów i historia.

D1–D5 oraz ich wartości (slot 30 minut, wspólne T = 7 × 24 godziny) są roboczymi założeniami próby. Użytkownik zezwolił kontynuować pracę, ale nie padło odrębne zatwierdzenie każdej decyzji. Nie trzeba powtarzać pytania o zatwierdzony zakres. Zmiany semantyki zobowiązań należy odróżniać od technicznych doprecyzowań.

## Stan roadmapy
- Zakres v1: zatwierdzony.
- Specyfikacja: kontrakt i tabela gotowe roboczo, pozostały niejednoznaczności wskazane w materiałach.
- Model: wykonano pierwszy, wydzielony fragment planera; pełny model współdziałania jeszcze nie powstał.
- Rdzeń aplikacji, trwały zapis produktu, interfejs i pilotaż: przed nami.

## Reguły korzystania z materiałów
Kontrakt opisuje wymagania, karta decyzji założenia polityki, tabela docelowe zachowanie, a kod i wyniki to dowody wyłącznie w sprawdzonym zakresie. Rozbieżność jest kwestią do zbadania — nie należy automatycznie uznawać, że kod zmienia wymagania albo że opis dowodzi działania kodu.

Zachowano sześć plików oryginalnego pakietu v0.4 bez zmian. Wcześniejsza karta odwołuje się do poprzedniego etapu; aktualny krok określają niniejsza instrukcja, raport v0.4 i prompt. Starsza rozmowa i tabela v0.3 nie są potrzebne do rozpoczęcia tego kroku.

## Odtworzenie i ograniczenia
Uruchom: python3 check_model.py --output results-reproduced.json.
Nie nadpisuj bazowego results.json. Wymagany jest Python 3.10+.

Oczekiwane wartości bazowe: 3 201 stanów w trzech osobnych konfiguracjach; 96 496 przejść z rozróżnieniem wejść; 38 368 krawędzi; 100 scenariuszy zakłóceń; 6 wykrytych mutacji.

TLC nie uruchomiono. Problem środowiska poprzedniej sesji nie przesądza o możliwościach nowej sesji. Wyniku dla 5–6 abstrakcyjnych slotów nie wolno przedstawiać jako dowodu dla produkcyjnych 336 slotów.

## Oczekiwany koniec kolejnej iteracji
Zaktualizowana tabela, wspólny wykonywalny model, wyniki sprawdzeń i raport pokrycia W1–W8. Przede wszystkim: ostatni projekt bez osiągnięcia celu, UZUPEŁNIENIE po blokadzie, zaległości oraz koszt i przeciążenie kolejki decyzji. Nowa sesja powinna wskazać pozostałe blokery przed implementacją produktu i jeden następny krok.
