import pytest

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

@pytest.mark.parametrize("role",["MANAGER", "Admin"])
def test_cannot_end_task_with_open_subtask(tasks_client,employee_with_role, role):
    role = employee_with_role(role)
    task1 = {
        "task":"test task",
        "status":"To Do",
        "started":2013,
        "creator":{"id_number":role["id_number"]},
        "assignedEmployee":{"id_number":role["id_number"]}
    }
    creator = tasks_client.create_task(task1)
    taskParentID = creator.json()["task_id"]

    assert creator.status_code == 201
    task2 = {
        "task":"test subtask",
        "status":"To Do",
        "started":2013,
        "creator":{"id_number":role["id_number"]},
        "assignedEmployee":{"id_number":role["id_number"]}
    }
    subtask = tasks_client.add_subtask(taskParentID, task2)
    endTask = tasks_client.update_status(taskParentID,role["id_number"],"Done")

    assert endTask.status_code == 409

    updated = tasks_client.get_task(taskParentID)
    assert updated.json()["status"] != "Done"