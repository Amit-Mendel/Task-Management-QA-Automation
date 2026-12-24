# Task Management QA Automation

Automated tests for my own Java backend, [Task-Management-Backend-System](https://github.com/Amit-Mendel/Task-Management-Backend-System). The tests are written in Python with **pytest** and **requests**, and they also check the SQL Server database directly with **pymssql**.

I built this project to practice test automation, so it covers the things a QA automation engineer is usually asked about: a client layer, fixtures, negative tests, a permissions matrix, and database verification.

## What is tested

| Area | Folder | What it checks |
|---|---|---|
| API | `tests/api` | creating and listing employees, duplicates (409), missing fields (400), creating, reading and closing tasks, and the rule that a task can't be closed while it has an open sub-task (409) |
| Permissions | `tests/permissions` | which roles (Admin, Manager, Employee, Viewer) may create tasks, and that a non-existent creator is rejected |
| Database | `tests/db` | after an API call, the data really is in SQL: employee saved, task saved, status updated, assignee updated, task deleted, sub-task linked to its parent |

Two known backend bugs are documented as `xfail` tests (the test is expected to fail until the bug is fixed). Right now that is: the server accepts a negative employee ID.

## How the code is organised

```
clients/        talks to the system (HTTP: employees_client, tasks_client; SQL: db_client)
conftest.py     fixtures: ready-made things a test can ask for (clients, test employees...)
tests/          the tests, which only call clients and check results with assert
```

Tests never call `requests` directly. If an endpoint changes, only the matching client needs to change.

## Running it

You need Python 3.12, and the backend running (see its README: Docker Desktop and a `.env` file).

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (on Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Create your own `.env` file by copying `.env.example`. `DB_PASSWORD` must be the same password you set for the backend's database. The `.env` file is ignored by git and is never committed.

```bash
pytest
```

By default the tests use `http://127.0.0.1:8080`. Set the `BASE_URL` environment variable to test another address.

## Notes

- The tests create new employees and tasks on every run, so the database grows over time. To reset it, run `docker compose down -v` in the backend folder.
- Test data uses generated IDs so tests don't depend on each other.
