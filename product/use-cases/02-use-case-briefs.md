# Krótkie opisy przypadków użycia

Data: 2026-09-30. Wersja: 0.1. Status: robocze opisy do rozwinięcia. Zakres, priorytety i identyfikatory zachowano z [katalogu celów](01-actor-goals.md); pojęcia zgodne ze [słownikiem](../glossary.md).

Aktorem głównym jest użytkownik, systemem — cała aplikacja. AI opcjonalnie wspiera UC-02. Opisy przedstawiają sytuację wejściową, interakcję i wynik. Nie są jeszcze pełną specyfikacją gwarancji, błędów ani testów.

## UC-01 Zachować myśl do późniejszego opracowania

Użytkownik ma myśl, którą chce zachować. Wprowadza tekst, a system trwale zapisuje wpis z oryginalną treścią i udostępnia go w inboxie. Nie wymaga projektu, celu, terminu ani klasyfikacji. Potwierdza zapis dopiero po jego powodzeniu; wpis pozostaje dostępny po ponownym uruchomieniu aplikacji.

## UC-02 Ustalić znaczenie wpisu i zdecydować co z nim zrobić

Użytkownik wybiera nieopracowany wpis lub wraca do zachowanego szkicu. Doprecyzowuje znaczenie i decyduje o dalszym postępowaniu: działaniu, projekcie, oczekiwaniu, kiedyś/może, materiale lub odrzuceniu. System zapisuje odpowiedzi i przyjęty wynik, zachowując oryginał. Opcjonalne pytania i propozycje AI wymagają oceny użytkownika; ręczna ścieżka działa bez AI. Przerwanie zachowuje szkic, ale nie oznacza zakończenia opracowania ani przyjęcia propozycji.

## UC-03 Uaktualnić sposób prowadzenia istniejącej sprawy

Użytkownik chce zmienić sposób dalszego postępowania z prowadzoną sprawą. Przegląda jej zapis i określa zmianę, np. rezultatu projektu, następnego działania, materiałów, oczekiwania lub rzeczywistego terminu. Może też przenieść sprawę do kiedyś/może albo zdecydować o zamknięciu projektu. System zapisuje nową decyzję i podstawową historię zmiany. Zamknięcie rozróżnia osiągnięcie rezultatu i rezygnację; nie wynika automatycznie z odhaczenia działań.

## UC-04 Przeprowadzić przegląd własnych spraw w określonym zakresie

Użytkownik rozpoczyna przegląd albo wznawia zapisany. System przedstawia sprawy z ustalonego zakresu: inbox, terminy, projekty i działania, oczekiwanie oraz kiedyś/może. Użytkownik ocenia kolejne sprawy, potwierdza aktualność albo podejmuje zmianę według UC-02, UC-03 lub UC-08. Może pomijać sprawy i przerywać sesję. System zachowuje miejsce przerwania oraz rozróżnia przejrzane, pominięte i pozostałe sprawy. Cały przegląd jest ukończony dopiero po przejrzeniu jego zakresu; wykonanie działań nie jest wymagane.

## UC-05 Wybrać działanie i odzyskać kontekst potrzebny do rozpoczęcia

Użytkownik chce rozpocząć pracę lub wrócić do niej po przerwie. Wybiera istniejące działanie, a system przedstawia dostępne uzasadnienie, miejsce przerwania, pierwszy krok i materiały. Brakujące informacje pozostają jawne. Użytkownik otrzymuje zapisany kontekst bez obowiązku opracowania całego inboxu. Sam odczyt nie oznacza rozpoczęcia pracy, przyjęcia nowych zobowiązań ani ukończenia działania.

## UC-06 Zachować wynik pracy i miejsce powrotu

Użytkownik kończy lub przerywa pracę nad działaniem. Zapisuje wynik lub miejsce przerwania; może zadeklarować ukończenie, oczekiwanie albo rezygnację. System trwale zachowuje przekazane informacje i udostępnia je przy powrocie. Deklaracja ukończenia ma zapisaną datę. Sama notatka nie oznacza ukończenia, a ukończenie działania nie zamyka projektu. Decyzję dotyczącą całego projektu obsługuje UC-03.

## UC-07 Odnaleźć wcześniej zachowaną sprawę lub materiał

Użytkownik potrzebuje wcześniejszego zapisu. Przegląda lub wyszukuje własne sprawy i materiały, także poza inboxem. System przedstawia pasujące zapisy i pozwala odczytać wybrany; gdy ich nie ma, pokazuje brak wyników. Odczyt nie zmienia decyzji użytkownika ani nie oznacza przejrzenia sprawy w przeglądzie GTD. Dalsza aktualizacja lub wybór działania należą do UC-03 lub UC-05.

## UC-08 Poprawić omyłkowo zapisane dane lub oznaczenie ukończenia

Użytkownik zauważa błędną treść lub omyłkowe oznaczenie ukończenia. Wskazuje zapis i wprowadza korektę. System zachowuje poprawiony stan oraz podstawową historię pozwalającą rozpoznać zmianę; oryginalna treść przechwycenia pozostaje zachowana. Naprawa błędu jest odróżniona od nowej decyzji o sposobie prowadzenia sprawy, opisanej w UC-03.

## UC-09 Zachować własną kopię danych

Użytkownik chce zabezpieczyć dane poza bieżącym zbiorem aplikacji. Zleca eksport, a system tworzy kopię w obsługiwanym formacie i udostępnia ją użytkownikowi. Potwierdza powodzenie dopiero po utworzeniu kopii; nie zmienia przy tym spraw ani decyzji. Możliwość odtworzenia kopii wymaga osobnego sprawdzenia w UC-10.

## UC-10 Odzyskać dane z wcześniej zachowanej kopii

Użytkownik wskazuje własną kopię do odtworzenia. System sprawdza jej format i poprawność oraz przedstawia skutek operacji dla istniejących danych. Użytkownik świadomie zatwierdza odtworzenie, po którym odzyskane dane są dostępne do pracy. Błędna lub nieobsługiwana kopia nie może zastąpić bieżących danych. Dokładne zasady zastępowania danych i ochrony przed częściowym odtworzeniem wymagają rozwinięcia przed implementacją.

## Następny krok

Zapisano [pełny UC-01](UC-01-capture-thought.md), w tym obsługę błędu zapisu, nieznanego wyniku i ponowienia bez duplikacji. Dalsze zadania i otwarte szczegóły wskazuje ten dokument. Pozostałe nierozstrzygnięte reguły wymienione w [katalogu](01-actor-goals.md) nadal wymagają dopracowania; te opisy nie zamykają ich domyślnie.
