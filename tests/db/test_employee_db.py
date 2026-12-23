
def test_created_employee_is_saved_in_db(employees_client, db_client, new_employee_data):
    response = employees_client.create_employee(new_employee_data)
    assert response.status_code == 201

    row = db_client.get_employee(new_employee_data["id_number"])
    assert row is not None
    assert row["first_name"] == new_employee_data["first_name"]
    assert row["last_name"] == new_employee_data["last_name"]