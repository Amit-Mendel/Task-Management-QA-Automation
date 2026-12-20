import requests


class TasksClient:
    def __init__(self, base_url):
        self.url = f"{base_url}/api/tasks"

    def create_task(self, task_data):
        response = requests.post(self.url, json = task_data)
        return response

    def get_task(self, task_id):
        response = requests.get(f"{self.url}/{task_id}")
        return response

    def update_status(self, task_id, employee_id, status):
        body = {"employee_id": employee_id, "status": status}
        response = requests.patch(f"{self.url}/{task_id}/status", json=body)
        return response

    def add_subtask(self, parent_id, task_data):
        response = requests.post(f"{self.url}/{parent_id}/subtasks", json = task_data)
        return response