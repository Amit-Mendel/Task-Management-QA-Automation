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