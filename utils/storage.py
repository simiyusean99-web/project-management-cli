import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DATA_FILE = os.path.join("data", "db.json")


def load_data() -> tuple[list[User], list[Project], list[Task]]:
    """Load users, projects, and tasks from JSON storage."""
    if not os.path.exists(DATA_FILE):
        return [], [], []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except (json.JSONDecodeError, OSError):
        return [], [], []

    users = [User.from_dict(u) for u in raw.get("users", [])]
    projects = [Project.from_dict(p) for p in raw.get("projects", [])]
    tasks = [Task.from_dict(t) for t in raw.get("tasks", [])]
    return users, projects, tasks


def save_data(users: list[User], projects: list[Project], tasks: list[Task]) -> None:
    """Save users, projects, and tasks to JSON storage."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    payload = {
        "users": [u.to_dict() for u in users],
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)