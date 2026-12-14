# Diploma QA Automation Project

UI and REST API test automation for GitHub.

Stack: Python 3, pytest, Selenium WebDriver, requests, Allure, flake8.

## Setup

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

Then put a personal access token into GITHUB_TOKEN inside .env.

## Run

    pytest -m api
    pytest -m ui
    pytest --alluredir=allure-results
    allure serve allure-results

## Structure

    config.py              - settings and env loading
    pages/github_pages.py  - Page Object for the GitHub UI
    tests/test_ui.py       - 5 Selenium UI tests (marker: ui)
    tests/test_api.py      - 5 REST API tests (marker: api)
