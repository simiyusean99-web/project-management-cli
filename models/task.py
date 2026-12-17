class Task:
    """Represents a task within a project, assigned to a user."""

    VALID_STATUSES = ("pending", "in-progress", "completed")
    _id_counter = 1

    def __init__(
        self,
        title: str,
        project_id: int,
        assigned_to: int,
        status: str = "pending",
        task_id: int = None,
    ):
        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to
        self.status = status
        if task_id is None:
            self.id = Task._id_counter
            Task._id_counter += 1
        else:
            self.id = task_id
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}.")
        self._status = value

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            title=data["title"],
            project_id=data["project_id"],
            assigned_to=data["assigned_to"],
            status=data["status"],
            task_id=data["id"],
        )

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"