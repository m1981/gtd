# GTD — uruchomienie weryfikacji v0.5

Python 3.10+, bez dodatkowych pakietów. Kod, nazwy i komunikaty wykonawcze są po angielsku; dokumentacja po polsku.

Uruchamiaj z katalogu projektu, bez opcji `-O`, ponieważ sprawdzenia używają `assert`:

```bash
python3 check_model.py --output results-reproduced.json
python3 check_integrated_model.py --output results-v0-5.json
```

Nowy skrypt porównuje bazowy i odtworzony JSON przed rozpoczęciem sprawdzeń. Nie nadpisuj `results.json`. Oryginalny model i materiały v0.4 są zachowane.

- `check_integrated_model.py` — wspólny model planera, celów, przydziałów i kolejki; scenariusze, ograniczone wyliczanie prefiksów zdarzeń oraz mutacje.
- `results-v0-5.json` — wynik, pełne stany końcowe i ślady 50 scenariuszy, liczniki eksploracji i kontrprzykłady mutacji.
- `gtd-tabela-przejsc-v0-5.md` — wykonywalna semantyka, jawne założenia i braki.
- `gtd-raport-weryfikacji-v0-5.md` — wyniki, W1–W8 i bramka do implementacji.

Odtworzenie konkretnego scenariusza lub mutacji:

```bash
python3 - <<'PY'
from check_integrated_model import run_case
run_case("unblock_backlog", phase=0)
run_case("unblock_backlog", phase=0, mutation="unblock_resets_deadline")
PY
```

Drugie wywołanie celowo zgłasza `AssertionError: immutable_job_identity`. Parametry pozostałych kontrprzykładów są w `mutations` w JSON. Nie są to wyniki TLC ani dowód dla produkcyjnych 336 slotów.
