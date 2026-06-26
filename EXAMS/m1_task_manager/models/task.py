from dataclasses import dataclass
from enum import Enum

class Status(Enum):
    ACTIVE = "active"
    DONE = "done"

@dataclass
class Task:
    name: str
    id: int
    status: Status

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(data["name"], int(data["id"]), Status(data["status"]))
    
    def to_dict(self) -> dict:
        return {"name": self.name, "id": self.id, "status": self.status.value}