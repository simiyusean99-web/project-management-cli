from models.person import Person


class User(Person):
    """Represents a user who can own projects."""

    _id_counter = 1

    def __init__(self, name: str, email: str, user_id: int = None):
        super().__init__(name, email)
        if user_id is None:
            self.id = User._id_counter
            User._id_counter += 1
        else:
            self.id = user_id
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(name=data["name"], email=data["email"], user_id=data["id"])

    def __repr__(self) -> str:
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"