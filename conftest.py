import os
import time
import pytest

from clients.db_client import DbClient
from clients.employees_client import EmployeesClient
from clients.tasks_client import TasksClient

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "http://localhost:8080")

@pytest.fixture(scope="session")
def employees_client(base_url):
    return EmployeesClient(base_url)


@pytest.fixture
def new_employee_data():
    unique_id = time.time_ns() % 1_000_000_000
    return {
        "id_number": unique_id,
        "first_name": "Dana",
        "last_name": "Test",
        "role": {"role": "Employee", "salary": 10000, "desc": "QA test"},
        "working_since": 2024
    }


@pytest.fixture(scope="session")
def tasks_client(base_url):
    return TasksClient(base_url)


def _create_employee_with_role(employees_client, role):
    data = {
        "id_number": time.time_ns() % 1_000_000_000,
        "first_name": role,
        "last_name": "Test",
        "role": {"role": role, "salary": 10000, "desc": "QA test"},
        "working_since": 2024
    }
    response = employees_client.create_employee(data)
    assert response.status_code == 201
    return data


@pytest.fixture
def viewer(employees_client):
    return _create_employee_with_role(employees_client, "Viewer")


@pytest.fixture
def regular_employee(employees_client):
    return _create_employee_with_role(employees_client, "Employee")


@pytest.fixture
def employee_with_role(employees_client):
    def make(role):
        return _create_employee_with_role(employees_client, role)
    return make

@pytest.fixture(scope="session")
def db_pass():
    return os.getenv("DB_PASSWORD", "YourPassword123!")

@pytest.fixture(scope="session")
def db_client(db_pass):
    return DbClient(db_pass)