# GTD — pakiet weryfikacyjny v0.4

Uruchomienie bez dodatkowych pakietów:

```bash
python3 check_model.py --output results.json
```

Wymagany Python 3.10 lub nowszy. Skrypt generuje wyniki w JSON i kończy się błędem, jeżeli model bazowy nie przejdzie sprawdzenia albo oczekiwana mutacja nie zostanie wykryta.

Pliki:

- `gtd-tabela-przejsc-v0-4.md` — specyfikacja procesu i zakres pokrycia.
- `gtd-raport-weryfikacji-v0-4.md` — wyniki, znalezione kontrprzykłady i ograniczenia.
- `check_model.py` — samodzielny model i mechanizm sprawdzania.
- `results.json` — dokładny wynik uruchomienia, statystyki i odtwarzalne ślady błędów.
- `gtd-karta-decyzji-v1.md` — kopia wejściowej karty D1–D5, bez zmiany jej statusu na zatwierdzony.

To własny eksplorator skończonego grafu stanów w Pythonie, nie TLC i nie implementacja aplikacji. TLC nie zostało uruchomione: lokalna Java nie startowała z powodu brakującej biblioteki, a pobranie dystrybucji narzędzia nie powiodło się w dostępnym czasie. Nie są tu dostarczane niewykonane pliki TLA+ przedstawiane jako sprawdzone.

Pełne przeszukanie dotyczy wyłącznie opisanego modelu planera. Blokady i utratę dostępności badamy osobno w ograniczonych scenariuszach. Rozmiar modelu, założenia oraz elementy poza zakresem są jawne w raporcie i JSON.
