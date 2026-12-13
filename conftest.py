import os
import time
import pytest

from clients.employees_client import EmployeesClient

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