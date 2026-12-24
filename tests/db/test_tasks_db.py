from conftest import tasks_client, db_client


def test_status_update_is_saved_in_db(tasks_client, db_client, regular_employee):
    task = {
        "task":"Figure out monday",
        "status":"To Do",
        "started":2025,
        "creator": {"id_number": regular_employee["id_number"]},
        "assignedEmployee": {"id_number": regular_employee["id_number"]}
    }
    creator = tasks_client.create_task(task)
    assert creator.status_code == 201

    taskID = creator.json()["task_id"]
    response = tasks_client.update_status(taskID, regular_employee["id_number"], "DONE")
    assert response.status_code == 200

    row = db_client.get_task(taskID)
    assert row["status"] == "DONE"

def test_task_deleted_from_db(tasks_client, employee_with_role,db_client):
    newEmployee = employee_with_role("MANAGER")
    newTask = {
        "task":"Test delete task",
        "status":"To Do",
        "started":2025,
        "creator": {"id_number": newEmployee["id_number"]},
        "assignedEmployee": {"id_number": newEmployee["id_number"]}
    }
    created = tasks_client.create_task(newTask)
    assert created.status_code == 201

    taskID = created.json()["task_id"]

    row = db_client.get_task(taskID)
    assert row is not None

    updated = tasks_client.delete_task(taskID, newEmployee["id_number"])
    assert updated.status_code == 200

    row_after = db_client.get_task(taskID)
    assert row_after is None

def test_task_created_saved_in_db(tasks_client, db_client, employee_with_role):
    newEmployee = employee_with_role("MANAGER")
    newTask = {
        "task": "Test delete task",
        "status": "To Do",
        "started": 2025,
        "creator": {"id_number": newEmployee["id_number"]},
        "assignedEmployee": {"id_number": newEmployee["id_number"]}
    }
    created = tasks_client.create_task(newTask)
    assert created.status_code == 201

    taskID = created.json()["task_id"]
    row = db_client.get_task(taskID)
    assert row is not None
    assert row["task_description"] == newTask["task"]
    assert row["status"] == newTask["status"]
    assert row["started"] == newTask["started"]
    assert row["creator_id"] == newEmployee["id_number"]
    assert row["assigned_employee_id"] == newEmployee["id_number"]

def test_assigned_to_task_is_updated(tasks_client,employee_with_role,regular_employee,db_client):
    newEmployee = employee_with_role("MANAGER")
    newTask = {
        "task": "Test delete task",
        "status": "To Do",
        "started": 2025,
        "creator": {"id_number": newEmployee["id_number"]},
        "assignedEmployee": {"id_number": newEmployee["id_number"]}
    }
    created = tasks_client.create_task(newTask)
    assert  created.status_code == 201

    taskID = created.json()["task_id"]
    newAssigned = tasks_client.update_assign(taskID,newEmployee["id_number"], regular_employee["id_number"])
    assert newAssigned.status_code == 200

    from_db = db_client.get_task(taskID)
    assert from_db["assigned_employee_id"] == regular_employee["id_number"]

def test_subtask_equals_mainTask(tasks_client, employee_with_role,db_client):
    newEmployee1 = employee_with_role("MANAGER")
    newTask1 = {
        "task": "Test delete task",
        "status": "To Do",
        "started": 2025,
        "creator": {"id_number": newEmployee1["id_number"]},
        "assignedEmployee": {"id_number": newEmployee1["id_number"]}
    }
    first_created = tasks_client.create_task(newTask1)
    assert first_created.status_code == 201

    newEmployee2 = employee_with_role("Admin")
    newTask2 = {
        "task": "subTest delete task",
        "status": "To Do",
        "started": 2025,
        "creator": {"id_number": newEmployee2["id_number"]},
        "assignedEmployee": {"id_number": newEmployee2["id_number"]}
    }
    parent_ID = first_created.json()["task_id"]

    addSubTask = tasks_client.add_subtask(parent_ID, newTask2)
    assert addSubTask.status_code == 201
    sub_id = addSubTask.json()["task_id"]
    row = db_client.get_task(sub_id)

    assert row["parent_task_id"] == parent_ID


