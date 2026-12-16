import pytest

@pytest.mark.parametrize("missing_field", ["first_name", "last_name", "role"])
def test_create_employee_without_field_returns_400(employees_client, new_employee_data, missing_field):
    del new_employee_data[missing_field]
    response = employees_client.create_employee(new_employee_data)
    assert response.status_code == 400


@pytest.mark.xfail(reason="BUG: server accepts a negative ID", strict=True, raises=AssertionError)
def test_create_employee_with_negative_id_returns_400(employees_client, new_employee_data):
    new_employee_data["id_number"] = -new_employee_data["id_number"]
    response = employees_client.create_employee(new_employee_data)
    assert response.status_code == 400
