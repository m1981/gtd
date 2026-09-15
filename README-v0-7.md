# GTD — uruchomienie weryfikacji v0.7

Python 3.10+, biblioteka standardowa. Z katalogu projektu:

```bash
python3 check_model_v0_7.py --output results-v0-7.json
```

Nie używaj `-O`; model odmawia działania bez asercji. Każda niespełniona własność lub niewykryta mutacja kończy proces błędem. Wynik powstaje po zakończeniu całego zestawu. Kod jest po angielsku, dokumentacja po polsku.

Model korzysta z niezmienionych `check_model_v0_6.py`, `check_integrated_model.py` i `check_model.py`. Wynik zawiera SHA-256 wszystkich czterech źródeł. Nie wymaga plików wynikowych poprzednich prób.

- [Tabela v0.7](gtd-tabela-przejsc-v0-7.md) — przejścia i jawne założenia.
- [Raport v0.7](gtd-raport-weryfikacji-v0-7.md) — zakres sprawdzeń i ograniczenia.
- [Wyniki](results-v0-7.json) — scenariusze ze śladami, przypadki graniczne, regresja, drzewo wyborów i mutacje.

Wybrany scenariusz i odtwarzalny błąd:

```bash
python3 - <<'PY'
from check_model_v0_7 import run_scenario
print(run_scenario("resume", phase=0).review())
run_scenario("resume", phase=0, mutation="reopen_cancelled_job")
PY
```

Drugie wywołanie ma zgłosić `AssertionError: closed_job_immutable`. Parametry innych mutacji i ich pełne ślady znajdują się w `mutations` w JSON.

Historyczne v0.6 można odtworzyć osobno:

```bash
python3 check_model_v0_6.py --output results-v0-6-reproduced.json
```

Nie nadpisuj historycznych `results.json`, `results-v0-5.json` ani `results-v0-6.json`. Wyniki v0.7 nie są pełnym przeszukaniem grafu ani wykonaniem TLC.
