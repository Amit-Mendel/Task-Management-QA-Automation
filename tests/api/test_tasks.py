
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

def test_creator_can_close_task(tasks_client, regular_employee):
    task = {
        "task":"test task",
        "status":"To Do",
        "started":2013,
        "creator":{"id_number":regular_employee["id_number"]},
        "assignedEmployee":{"id_number":regular_employee["id_number"]}
    }

    creator = tasks_client.create_task(task)
    assert  creator.status_code == 201
    taskID = creator.json()["task_id"]
    response = tasks_client.update_status(taskID,regular_employee["id_number"], "Done")

    assert response.status_code==200

    updated = tasks_client.get_task(taskID)
    assert updated.json()["status"] == "Done"