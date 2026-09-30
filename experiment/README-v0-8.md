# GTD — uruchomienie v0.8

Python 3.10+, biblioteka standardowa. Z katalogu projektu:

```bash
python3 check_model_v0_8.py --output results-v0-8.json
```

Nie używaj `-O`: asercje są częścią weryfikacji. Błąd własności lub niewykryta mutacja kończy proces błędem. Wynik zapisuje się po przejściu całego zestawu.

Model wymaga niezmienionych modułów `check_model.py`, `check_integrated_model.py`, `check_model_v0_6.py` i `check_model_v0_7.py`. Nie wymaga wcześniejszych plików wynikowych. JSON zawiera SHA-256 pięciu źródeł.

- [Tabela v0.8](gtd-tabela-przejsc-v0-8.md) — protokół edycji, reguły i założenia.
- [Raport v0.8](gtd-raport-weryfikacji-v0-8.md) — wyniki i ograniczenia.
- [Wyniki](results-v0-8.json) — scenariusze, raporty wersji, regresja, drzewo wyborów i kontrprzykłady.
- [Roadmapa](ROADMAP.md) — wykonane i pozostałe etapy.

Przykład raportu wersji:

```bash
python3 - <<'PY'
from check_model_v0_8 import run_scenario
m = run_scenario("success_after_reduction", phase=0)
for row in m.success_report():
    if row["goal"] == 0:
        print(row["version"], row["target"], row["result"])
PY
```

Oczekiwane: `1 10 superseded` oraz `2 5 achieved`.

Odtworzenie mutacji:

```bash
python3 - <<'PY'
from check_model_v0_8 import run_scenario
run_scenario("success_after_reduction", mutation="success_for_all_versions")
PY
```

Oczekiwany błąd: `AssertionError: success_attributed_to_exact_version`. Pozostałe parametry i ślady są w `mutations` w JSON. Wyniki historyczne pozostają bez nadpisania; bieżący wynik nie jest pełnym przeszukaniem grafu ani wynikiem TLC.
