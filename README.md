# Selenidas

Minimalny framework testów e2e w Pythonie z Selenium + Pytest, inspirowany ergonomią Playwright.

## Szybki start

1. Utwórz i aktywuj wirtualne środowisko (opcjonalnie):
   - python -m venv .venv
   - source .venv/bin/activate
2. Zainstaluj zależności:
   - pip install -r requirements.txt
3. Zainstaluj pakiet w trybie edytowalnym:
   - pip install -e .
4. Uruchom test przykładowy (domyślnie pomijany):
   - RUN_E2E=1 pytest -q

## Struktura

- `selenidas/` – kod frameworka
- `tests/` – testy przykładowe
- `artifacts/` – artefakty (np. zrzuty ekranu)
- `pytest.ini` – konfiguracja Pytest

## Konfiguracja (ENV)

Zmienne opisane w `ENV_VARS.md`. Kopię `.env` możesz przygotować ręcznie (plik .env.example jest zablokowany w tym workspace).


