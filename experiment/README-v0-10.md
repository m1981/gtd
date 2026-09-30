# GTD — uruchomienie v0.10

Python 3.10+, biblioteka standardowa, z katalogu projektu:

```bash
python3 check_model_v0_10.py --output results-v0-10.json
```

Nie używaj `-O`: weryfikacja wymaga asercji. JSON zapisuje się po przejściu całego zestawu, włącznie z wykryciem mutacji. Nowy moduł korzysta z niezmienionych wcześniejszych modułów od `check_model.py` do `check_model_v0_9.py`; pliki historycznych wyników nie są wymagane do uruchomienia. Wynik zawiera SHA-256 siedmiu źródeł.

- [Tabela przejść](gtd-tabela-przejsc-v0-10.md) — przygotowanie, dwie płatności i atomowe zakończenie.
- [Raport](gtd-raport-weryfikacji-v0-10.md) — zakres, wyniki i ograniczenia.
- [Wyniki](results-v0-10.json) — ślady scenariuszy, przypadków granicznych i kontrprzykładów, liczniki regresji i drzewa.
- [Roadmapa](ROADMAP.md) — pozostała praca.

Przykład naprawy i wznowienia zawieszonego celu:

```bash
python3 - <<'PY'
from check_model_v0_10 import run_scenario
m = run_scenario("resume")
r = m.repairs[0]
print(r.state, r.prepared, r.finished)
print(m.goals[0].status)
PY
```

Oczekiwane: `committed 24 29` oraz `ready`. Obie sprawy zamykają się w t=29; płatności przypadają na t=24 i t=29. Wcześniejsza historia pozostaje.

Reprodukcja celowego błędu:

```bash
python3 - <<'PY'
from check_model_v0_10 import run_scenario
run_scenario("pause", mutation="partial_repair_commit")
PY
```

Oczekiwane: `AssertionError: no_partial_repair_effects`. To ograniczony model Python, nie wynik TLC ani gotowy mechanizm transakcji aplikacji.
