# Task Management QA Automation

[![Tests](https://github.com/Amit-Mendel/Task-Management-QA-Automation/actions/workflows/tests.yml/badge.svg)](https://github.com/Amit-Mendel/Task-Management-QA-Automation/actions/workflows/tests.yml)

This is the test suite for my own backend, [Task-Management-Backend-System](https://github.com/Amit-Mendel/Task-Management-Backend-System) (Java + SQL Server). I wrote it to learn test automation properly instead of only reading about it.

The tests are in Python with pytest and requests. Some of them also open the database directly, because "the API said OK" and "it's really saved" are two different things. I found that out the hard way, more on that below.

The latest test report is here: https://amit-mendel.github.io/Task-Management-QA-Automation/

## What's covered

- **API** (`tests/api`): creating and listing employees, duplicates (409), missing fields (400), creating a task, reading it back, closing it, and the rule that a task can't be closed while it still has an open sub-task (409).
- **Permissions** (`tests/permissions`): who can create tasks (Admin, Manager and Employee yes, Viewer no) and what happens when the creator doesn't exist.
- **Database** (`tests/db`): after an API call I look in SQL and check the data is really there. Employee saved, task saved, status changed, assignee changed, task deleted, sub-task pointing at its parent.

## Bugs these tests found

- A Viewer trying to create a task got 400 instead of 403.
- Changing a status, changing the assignee and deleting a task worked in the API but were never written to SQL. After a restart everything was back to how it was.
- Assigning a task checked the role of the person being assigned, not the one doing the assigning.
- Still open: the server accepts a negative employee ID. That test is marked `xfail`, so it stays in the suite and will start complaining once the bug is fixed.

## How it's organised

```
clients/     the code that talks to the system (HTTP clients and a small SQL client)
conftest.py  fixtures: clients, ready-made employees and so on
tests/       the tests themselves
```

The tests never call `requests` directly. They go through the clients, so if an endpoint changes I fix it in one place.

## Running it locally

You need Python 3.12 and the backend running (see its README, you need Docker Desktop and a `.env` file there).

```bash
python -m venv .venv
.venv\Scripts\activate        # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and put in the same DB password you gave the backend. `.env` is in `.gitignore`, so it never gets committed.

```bash
pytest
```

The tests talk to `http://127.0.0.1:8080` by default. To point them somewhere else, set `BASE_URL`.

To see the Allure report on your machine (needs the Allure command line tool):

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## CI

Every push runs the whole thing on GitHub Actions (`.github/workflows/tests.yml`). It checks out this repo and the backend, starts the backend with Docker, runs the tests, and publishes the Allure report to GitHub Pages. The DB password is made up on the spot for each run, so there's no secret to manage.

## Good to know

- Every run creates new employees and tasks, so the database slowly fills up. `docker compose down -v` in the backend folder wipes it.
- Test data uses generated IDs, so the tests don't depend on each other.
