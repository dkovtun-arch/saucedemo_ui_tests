# SauceDemo Playwright Framework

[![CI](https://github.com/dkovtun-arch/saucedemo_ui_tests/actions/workflows/ci.yml/badge.svg)](https://github.com/dkovtun-arch/saucedemo_ui_tests/actions/workflows/ci.yml)

A Python + Playwright test framework built with Page Object Model (POM) for the SauceDemo web app.

## Tech Stack
- Python
- pytest
- pytest-playwright
- pytest-html

## Project Structure
- config: runtime configuration
- locators: UI selectors
- pages: page objects
- tests: test cases
- test_data: static data
- utils: helpers
- reports: test reports
- docs: documentation and test cases

## Test Cases
- [docs/test-cases.md](docs/test-cases.md)

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Run Tests
```bash
pytest
```

## Headless Mode
```bash
HEADLESS=false pytest
```

## Reports
HTML report is generated at:
- reports/report.html

## Configuration
- Base URL: set `BASE_URL` env or update in `config/config.py`.
- Default timeout: set `DEFAULT_TIMEOUT` env in milliseconds.
- Log level: set `LOG_LEVEL` env (e.g., INFO, DEBUG).
- Log file: set `LOG_FILE` env (default: reports/run.log).
- Log rotation: set `LOG_MAX_BYTES` and `LOG_BACKUP_COUNT` env.
- Log only on failure: set `LOG_ONLY_ON_FAIL=true`.
