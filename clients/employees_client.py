import requests


class EmployeesClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.url = f"{base_url}/api/employees"

    def get_employees(self):
        return requests.get(self.url)

    def create_employee(self, employee_data):
        response = requests.post(self.url,json = employee_data)
        return response