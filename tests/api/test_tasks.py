
def test_get_task_returns_created_task(tasks_client, regular_employee):
    task = {
        "task": "get me",
        "status": "To Do",
        "started": 2024,
        "creator": {"id_number": regular_employee["id_number"]},
        "assignedEmployee": {"id_number": regular_employee["id_number"]}
    }
    created = tasks_client.create_task(task)
    assert created.status_code == 201
    taskID = created.json()["task_id"]
    response = tasks_client.get_task(taskID)

    assert response.status_code == 200
    assert response.json()["task"] == "get me"
