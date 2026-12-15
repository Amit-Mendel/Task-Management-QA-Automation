import pytest

# Task data as the server expects it (see POST /api/tasks)


def build_task(creator, assignee, description):
    return {
        "task": description,
        "status": "To Do",
        "started": 2024,
        "creator": {"id_number": creator["id_number"]},
        "assignedEmployee": {"id_number": assignee["id_number"]},
    }


@pytest.mark.xfail(reason="BUG: Viewer gets 400 instead of 403", strict=True)
def test_viewer_cannot_create_task(tasks_client, viewer, regular_employee):
    task = build_task(viewer, regular_employee, "viewer task" )
    response = tasks_client.create_task(task)
    assert response.status_code == 403