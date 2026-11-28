# Playwright test suite

## Setup

Use Python 3.10 or later. Install the declared dependencies and a browser:

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Set credentials in environment variables or a local `.env` file. Never commit
`.env` or `config/secure_auth_state.json`.

| Variable | Used for |
|---|---|
| `STANDARD_USER`, `STANDARD_PASSWORD` | Authenticated feature tests |
| `LOCKED_USER`, `LOCKED_PASSWORD` | Locked-account tests |
| `FROZEN_USER`, `FROZEN_PASSWORD` | Frozen-account tests |

Only the credentials needed by a test are required. Missing credentials fail
with the relevant variable names and never print credential values.

## Running tests

```powershell
python -m pytest test/test_settings.py
python -m pytest --collect-only --env=qa
python -m pytest -m regression --env=qa --browser chromium
```

Supported environments are defined in `config/environments.yaml`. Select a
browser with `--browser chromium|firefox|webkit`; add `--headed` for local
interactive debugging. Tests run headless by default.

Allure results are written to `reports/allure-results`. Failed browser tests
attach screenshots and traces under `reports/traces`. These artifacts can
contain application data or authenticated browser state; treat them as
restricted and review them before sharing. The test runner does not delete old
Allure results, so use a separate `--alluredir` for isolated runs.

## Continuous integration

GitHub Actions runs settings tests and test collection on pushes and pull
requests. End-to-end browser runs are opt-in: set the repository variable
`RUN_E2E_TESTS` to `true` and configure the six credential variables above as
GitHub Actions secrets. The end-to-end job runs the regression suite in
Chromium, Firefox, and WebKit and retains its Allure and trace artifacts for
14 days.
