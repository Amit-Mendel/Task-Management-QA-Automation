import requests

def test_hello_endpoint_is_alive(base_url):
    response = requests.get(f"{base_url}/api/hello")
    assert response.status_code == 200

def test_get_employees_returns_200_and_list(base_url):
    response = requests.get(f"{base_url}/api/employees")
    assert response.status_code == 200
    data = response.json()
    assert "employees" in data
    assert isinstance(data["employees"], list)

    for employee in data["employees"]:
        assert "id" in employee
        assert "full_name" in employee
        assert "role" in employee
        assert employee["id"] > 0


def test_create_employee_returns_201(base_url, new_employee_data):
    response = requests.post(f"{base_url}/api/employees", json=new_employee_data)
    assert response.status_code == 201


def test_get_same_id(base_url, new_employee_data):
    response = requests.post(f"{base_url}/api/employees", json = new_employee_data)
    assert response.status_code == 201

    second = requests.post(f"{base_url}/api/employees", json=new_employee_data)
    assert second.status_code == 409


def test_created_employee_appears_in_list(base_url, new_employee_data):
    requests.post(f"{base_url}/api/employees", json=new_employee_data)
    response = requests.get(f"{base_url}/api/employees")
    ids = [emp["id"] for emp in response.json()["employees"]]
    assert new_employee_data["id_number"] in ids
