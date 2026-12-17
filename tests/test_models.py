import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_user_validation():
    user = User("Bob", "BOB@Example.com")
    assert user.email == "bob@example.com"
    with pytest.raises(ValueError):
        User("Bad", "not-an-email")


def test_project_empty_title():
    with pytest.raises(ValueError):
        Project("", "desc", "2026-12-31", owner_id=1)


def test_task_status_validation():
    task = Task("Finish README", project_id=1, assigned_to=1)
    assert task.status == "pending"
    task.status = "completed"
    assert task.status == "completed"
    with pytest.raises(ValueError):
        task.status = "unknown"