# UX-RESUME-001 — próba odzyskania kontekstu

Wersja protokołu: 0.1, 2026-09-15. Status: **planned / not_run**. Źródło: [N02/N05 i H03](../../gtd-potrzeby-uzytkownika-adhd-v1.md). Powiązanie: [wymagania karty](requirements.md), REQ-RESUME-001–007, rewizja 1.

## Pytanie

Czy karta pomaga tej osobie odzyskać sens, stan pracy, najbliższy krok i materiały po przerwie, z mniejszym wysiłkiem niż jej dotychczasowy zapis? Czy przygotowanie i utrzymanie tych informacji nie dokłada uciążliwego obowiązku?

Przejście TC nie odpowiada na te pytania. Próba z użytkownikiem nie zastępuje testów poprawności wyboru notatki i ochrony historii. W tej próbce nie badamy leczenia ADHD ani nie wnioskujemy o wszystkich użytkownikach.

## Przygotowanie po stronie prowadzącego

1. Wybrać jedną rzeczywistą sprawę po przerwie. Wystarczy istniejąca notatka lub opis; nie wymagać oczyszczenia inboxu ani sporządzenia pełnego planu.
2. Zachować oryginalny zapis jako wariant A. Przygotować wariant B — kartę — wyłącznie z dostępnych informacji. Braki oznaczyć; nie dopowiadać użytkownikowi celu, motywacji ani stanu pracy. Zanotować każdą potrzebną dodatkową informację.
3. Z użytkownikiem sprawdzić poprawność danych wejściowych. Jeśli takie sprawdzenie przypomina mu cały temat, oznaczyć późniejszy wynik jako próbę z podpowiedzią, nie naturalny powrót po przerwie.
4. Przed próbą zapisać wersję karty, zestaw danych, kolejność wariantów i poniższe kryteria. Nie modyfikować progów po zobaczeniu wyniku.

## Karta demonstracyjna

Poniższy przykład jest syntetyczny, oparty na FIX-RESUME-001. Służy do przeglądu formy, nie jest historią użytkownika ani wynikiem badania. Tekst karty jest makietą polskiego interfejsu; dane testów automatycznych pozostają po angielsku. Adres `example.invalid` jest celowo niedziałającym przykładem; test nie sprawdza dostępu do zewnętrznego serwisu.

> **Porównaj opcje kopii zapasowej**
>
> **Po co:** odzyskać ważne pliki po awarii urządzenia — wersja celu 2.
> Projekt: skonfigurowanie kopii laptopa. Sprawdzona kopia daje możliwość odzyskania plików.
>
> **Na czym skończyłem:** porównano ceny; procedura odzyskania dla opcji B pozostaje niesprawdzona.
> Zapis: 2026-09-08T10:00:00Z.
>
> **Zapisany następny krok:** otwórz porównanie i sprawdź procedurę odzyskania dla opcji B.
>
> **Materiały:** Porównanie — https://example.invalid/comparison
>
> To odczyt kontekstu. Nie oznacza zarejestrowania pracy ani rozstrzygnięcia sprawy.

Dla próby wariantu brakujących danych usunąć zapisany krok. Oczekiwane: użytkownik rozpoznaje brak; nie sądzi, że program ustalił następne działanie. Dla starej wersji oznaczyć dawny krok i notatkę jako wymagające sprawdzenia aktualności. Nie oczekiwać, że uczestnik sam wykryje różnicę ukrytą w danych.

## Przebieg pierwszej sesji

Polecenie: „Wracasz do tej sprawy po przerwie. Pokaż, jak ustalisz, po co ją robisz, na czym skończyłeś i jaki będzie Twój pierwszy ruch”. Nie podpowiadać nazw kontrolek ani wymaganych odpowiedzi.

Najpierw obserwować oryginalny zapis, potem kartę. Oba warianty dotyczą tej samej sprawy, więc kolejność może poprawić wynik drugiej próby. Pierwsza sesja służy rozpoznaniu problemów i zrozumienia; nie daje uczciwego pomiaru przewagi czasowej. W późniejszej sesji użyć innej rzeczywistej sprawy i odwrócić kolejność, zapisując różnice trudności.

Prowadzący mierzy czas, notuje szukanie informacji, pomoc i pytania; użytkownik nie wypełnia rozbudowanego dziennika. Może zakończyć próbę bez ukończenia zadania. Proponowany limit jednej sesji wynosi 15 minut; osiągnięcie limitu zapisujemy jako przerwanie, nie zerowy czas lub sukces.

Po próbie poprosić o cztery informacje: związek z celem, ostatni stan, pierwszy krok, miejsce materiałów. Poprosić o ocenę wysiłku 0–4 (0: bez wysiłku, 4: zbyt obciążające, żeby kontynuować). To lokalna skala rozmowy, nie standaryzowana miara kliniczna.

## Kryteria interpretacji ustalone przed próbą

| Aspekt | Kryterium robocze | Znaczenie |
| --- | --- | --- |
| Zrozumienie pełnej karty | 4 z 4 informacji zgodnych z danymi, bez merytorycznej pomocy prowadzącego. | Wstępny sygnał zrozumiałości; nie dowód zmniejszenia wysiłku. |
| Braki i dawny kontekst | Użytkownik rozpoznaje brak lub nieaktualność zamiast uznać tekst za aktualną instrukcję. | Pomyłka wymaga poprawy formy, nawet jeśli TC wykazuje obecność etykiety. |
| Koszt wejścia | Zapis czasu, pomocy, szukania poza kartą oraz subiektywnego wysiłku. | Pierwsza sesja opisowa; brak arbitralnego limitu sekund jako gwarancji produktu. |
| Koszt utrzymania | Po próbie użytkownik raz zapisuje stan zakończonego kroku; notujemy czas, potrzebne pola i jego ocenę wysiłku. | Czysta karta przygotowana przez prowadzącego nie dowodzi łatwości jej utrzymania. |
| Wstępne wsparcie H03 | Zrozumienie spełnione, brak mylących informacji, użytkownik deklaruje przydatność i akceptowalny koszt utrzymania. | Uzasadnia dalszy pilot; nie ogłaszamy potwierdzonej skuteczności. |
| Wynik nierozstrzygający | Silny efekt przypomnienia, pomoc w odtworzeniu treści, brak rzeczywistej przerwy lub brak danych porównawczych. | Zachować obserwacje i powtórzyć odpowiedni fragment; nie wpisywać „pass”. |

To proponowane kryteria badania tej funkcji. Nie są już zatwierdzonymi normami jakości całej aplikacji. Wniosek może brzmieć: rozwijać, uprościć, zmienić hipotezę lub potrzebne dalsze dane.

## Formularz wyniku — celowo niewypełniony

- ID sesji, data: **brak — badanie niewykonane**.
- Wersja protokołu / karty / danych: do zapisania przed sesją.
- Rzeczywista długość przerwy i źródło notatki: do zapisania.
- Kolejność i zakres pomocy w przygotowaniu: do zapisania.
- A: czas, pomoc, szukanie kontekstu, ocena wysiłku: brak.
- B: czas, pomoc, szukanie kontekstu, ocena wysiłku: brak.
- Zrozumienie 0–4; zachowanie przy brakach/starej wersji: brak.
- Koszt utrzymania i opinia użytkownika: brak.
- Obserwacje oraz interpretacje zapisane osobno: brak.
- Wniosek, ograniczenia, wymagania do zmiany: **not_run**.

Przyszły raport traceability powinien pokazywać ten wynik jako niewykonany, nawet jeśli wszystkie testy programu kiedyś przejdą.
