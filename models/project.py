class Project:
    """Represents a project belonging to a user."""

    _id_counter = 1

    def __init__(
        self,
        title: str,
        description: str,
        due_date: str,
        owner_id: int,
        project_id: int = None,
    ):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_id = owner_id
        if project_id is None:
            self.id = Project._id_counter
            Project._id_counter += 1
        else:
            self.id = project_id
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        return cls(
            title=data["title"],
            description=data["description"],
            due_date=data["due_date"],
            owner_id=data["owner_id"],
            project_id=data["id"],
        )

    def __repr__(self) -> str:
        return f"Project(id={self.id}, title='{self.title}', owner_id={self.owner_id})"