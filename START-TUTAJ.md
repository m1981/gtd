# START TUTAJ — przekazanie projektu GTD
Data przygotowania: 2026-09-14.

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
