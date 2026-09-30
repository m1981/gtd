# GTD — uruchomienie v0.9

Python 3.10+, biblioteka standardowa, z katalogu projektu:

```bash
python3 check_model_v0_9.py --output results-v0-9.json
```

Nie używaj `-O`: model wymaga asercji. Niepowodzenie własności lub niewykryta mutacja kończy proces błędem; JSON zapisuje się po przejściu całego zestawu.

Nowy moduł korzysta z wcześniejszych źródeł `check_model.py`, `check_integrated_model.py` oraz `check_model_v0_6.py` do `check_model_v0_8.py`. Nie wymaga historycznych plików wynikowych. Wynik zapisuje SHA-256 sześciu źródeł. Nie nadpisuj wcześniejszych wyników.

- [Tabela v0.9](gtd-tabela-przejsc-v0-9.md) — przejścia i jawne założenia.
- [Raport v0.9](gtd-raport-weryfikacji-v0-9.md) — wynik, kontrprzykłady i ograniczenia.
- [Wyniki](results-v0-9.json) — scenariusze ze śladami, regresja, drzewo odpowiedzi, przypadki graniczne i mutacje.
- [Roadmapa](ROADMAP.md) — stan całości projektu.

Przykład:

```bash
python3 - <<'PY'
from check_model_v0_9 import run_scenario
m = run_scenario("repeated_renewal", phase=0)
print(m.goals[0].blocked_since, m.goals[0].block_until)
print(m.jobs[0].due, len(m.waiting_trials))
PY
```

Oczekiwane: `0 29` oraz `5 4`. Cztery próby nie zmieniły początku całej blokady ani D pracy.

Odtworzenie celowego błędu:

```bash
python3 - <<'PY'
from check_model_v0_9 import run_scenario
run_scenario("renew_overdue", mutation="renewal_resets_job_due")
PY
```

Oczekiwany błąd: `AssertionError: immutable_job_identity`. Inne parametry i ślady są w `mutations` w JSON. Wynik nie jest pełnym grafem stanów ani wykonaniem TLC.
