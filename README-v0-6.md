# GTD — weryfikacja v0.6

Python 3.10+, biblioteka standardowa. Uruchamiaj z katalogu projektu. Kod i komunikaty są po angielsku; dokumentacja po polsku.

```bash
python3 check_model_v0_6.py --output results-v0-6.json
```

Nie używaj `python -O`: skrypt odmawia uruchomienia, ponieważ asercje są częścią weryfikacji. Przypadek niespełnionej własności lub niewykrytej mutacji kończy proces błędem. Wynik JSON jest zapisywany po zakończeniu wszystkich sprawdzeń.

Nowy model korzysta z zachowanych modułów `check_integrated_model.py` i `check_model.py` dla struktur celów/przydziałów, zdarzeń i reguły przeplanowania. Zastępuje stan spraw, monitor, obsługę decyzji, wybór użytkownika i inwarianty wspólnego modelu. W JSON zapisuje SHA-256 wszystkich trzech źródeł. Pliki v0.4/v0.5 i ich wyniki pozostają historyczne.

- [Zasady U1–U7](gtd-ustalenia-v1-2026-09-15.md) — zakres zatwierdzenia użytkownika.
- [Tabela v0.6](gtd-tabela-przejsc-v0-6.md) — semantyka i jawne założenia próby.
- [Raport v0.6](gtd-raport-weryfikacji-v0-6.md) — wyniki, kontrprzykłady, ograniczenia i następny krok.
- [Wyniki](results-v0-6.json) — 169 scenariuszy ze śladami, statystyki dwóch ograniczonych eksperymentów i 10 kontrprzykładów mutacji.

Odtworzenie konkretnego scenariusza:

```bash
python3 - <<'PY'
from check_model_v0_6 import run_scenario
model = run_scenario("later_selection", phase=0)
print(model.review())
PY
```

Odtworzenie celowego błędu:

```bash
python3 - <<'PY'
from check_model_v0_6 import run_scenario
run_scenario("later_selection", phase=0, mutation="force_edf")
PY
```

Drugie polecenie ma zgłosić `AssertionError: user_selection_respected`. Inne nazwy i parametry znajdują się w `mutations` w JSON. Kolejne kroki są w `counterexample.trace`, stan końcowy i historia w `counterexample`.

Do odtworzenia starej próby bez nadpisania wyników historycznych:

```bash
python3 check_integrated_model.py --output results-v0-5-reproduced.json
```

Ten skrypt wymaga także istniejących `results.json` i `results-reproduced.json`. Nowy skrypt v0.6 nie zależy od plików wynikowych wcześniejszych prób. Żadne z tych uruchomień nie jest wykonaniem TLC ani niezależnym dowodem dla produkcyjnych parametrów.
