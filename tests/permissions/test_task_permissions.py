import pytest


def build_task(creator, assignee, description):
    return {
        "task": description,
        "status": "To Do",
        "started": 2024,
        "creator": {"id_number": creator["id_number"]},
        "assignedEmployee": {"id_number": assignee["id_number"]},
    }


@pytest.mark.xfail(reason="BUG: Viewer gets 400 instead of 403", strict=True, raises=AssertionError)
def test_viewer_cannot_create_task(tasks_client, viewer, regular_employee):
    task = build_task(viewer, regular_employee, "viewer task" )
    response = tasks_client.create_task(task)
    assert response.status_code == 403

def test_employee_can_create_task(tasks_client, employee_with_role, regular_employee):
    creator = employee_with_role("Employee")
    task = build_task(creator, regular_employee, "Normal Employee")
    response =  tasks_client.create_task(task)
    assert response.status_code == 201

def test_admin_can_create_task(tasks_client, employee_with_role, regular_employee):
    creator = employee_with_role("Admin")
    task = build_task(creator, regular_employee, "Admin")
    response =  tasks_client.create_task(task)
    assert response.status_code == 201

def test_manager_can_create_task(tasks_client, employee_with_role, regular_employee):
    creator = employee_with_role("MANAGER")
    task = build_task(creator, regular_employee, "Manager")
    response =  tasks_client.create_task(task)
    assert response.status_code == 201

def test_create_task_with_nonexistent_creator_returns_400(tasks_client,regular_employee):
    fake_creator = {"id_number": 999999999}
    task = build_task(fake_creator,regular_employee,"fake employee")
    response = tasks_client.create_task(task)
    assert response.status_code == 400